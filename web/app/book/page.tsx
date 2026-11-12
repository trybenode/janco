"use client";
/*
 * JANCO FILE DOCUMENTATION
 * Purpose: Guides customers through service details, gift recipients, scheduling, server quotes, and payment.
 * Why: It makes this interface available through the application router.
 * Uses or links to: web/components/ActionRow.tsx, web/components/AuthProvider.tsx, web/components/MobileHeader.tsx, web/components/Protected.tsx, web/components/SiteNav.tsx, web/components/ToastProvider.tsx, web/lib/api.ts, web/lib/catalog.ts; 3 more in docs/file-inventory.md.
 * Imported or linked from: web/app/about/page.tsx, web/app/nearby-janitors/page.tsx, web/app/portal/bookings/page.tsx, web/app/portal/page.tsx, web/app/pricing/page.tsx, web/app/room-scan/page.tsx, web/components/LandingPage.tsx, web/components/SiteNav.tsx.
 * Entry point: Framework-discovered Next.js entry point.
 */

import { ToastMessage } from "@/components/ToastProvider";

import { useEffect, useMemo, useState } from "react";
import {
  ArrowLeft,
  ArrowRight,
  Check,
  CircleHelp,
  Gift as GiftIcon,
  MapPin,
  ScanLine,
  ShieldCheck,
  Star,
  UserRound,
} from "lucide-react";
import { useRouter, useSearchParams } from "next/navigation";
import { Protected } from "@/components/Protected";
import { useAuth } from "@/components/AuthProvider";
import { SiteNav } from "@/components/SiteNav";
import { MobileHeader } from "@/components/MobileHeader";
import { ActionRow } from "@/components/ActionRow";
import { api } from "@/lib/api";
import { isSafePaystackUrl, safeCallbackUrl } from "@/lib/security";
import { normalizePlainText } from "@/lib/forms";
import {
  backendServiceType,
  money,
  serviceById,
  SERVICES,
} from "@/lib/catalog";
import type { Janitor, Quote, Service } from "@/lib/types";

const steps = ["Service", "Details", "Schedule", "Review"];
const today = () => new Date().toLocaleDateString("en-CA");

type Draft = {
  serviceId: string;
  bedrooms: number;
  toilets: number;
  livingRooms: number;
  kitchens: number;
  clothesCount: number;
  extras: Record<string, boolean>;
  entryMode: "manual" | "scan";
  scanArea: number;
  scanId?: string;
  date: string;
  time: string;
  frequency: string;
  occurrenceLimit: number;
  address: string;
  landmark: string;
  access: string;
  notes: string;
  janitorId: string;
  isGift: boolean;
  giftRecipientName: string;
  giftRecipientPhone: string;
};

function BookingContent() {
  const router = useRouter();
  const params = useSearchParams();
  const { profile } = useAuth();
  const giftQuery = params.get("gift") === "true";
  const [isGift, setIsGift] = useState(giftQuery);
  const [step, setStep] = useState(0);
  const [services, setServices] = useState<Service[]>(SERVICES);
  const [serviceId, setServiceId] = useState(
    params.get("service") ?? "house_cleaning",
  );
  const [bedrooms, setBedrooms] = useState(1);
  const [toilets, setToilets] = useState(1);
  const [livingRooms, setLivingRooms] = useState(1);
  const [kitchens, setKitchens] = useState(1);
  const [clothesCount, setClothesCount] = useState(10);
  const [extras, setExtras] = useState<Record<string, boolean>>({});
  const [entryMode, setEntryMode] = useState<"manual" | "scan">("manual");
  const [scanArea, setScanArea] = useState(0);
  const [scanId, setScanId] = useState("");
  const [date, setDate] = useState("");
  const [time, setTime] = useState("09:00");
  const [frequency, setFrequency] = useState("once");
  const [occurrenceLimit, setOccurrenceLimit] = useState(4);
  const [address, setAddress] = useState(
    isGift ? "" : (profile?.address ?? ""),
  );
  const [landmark, setLandmark] = useState(
    isGift ? "" : (profile?.landmark ?? ""),
  );
  const [access, setAccess] = useState("No special access instructions");
  const [notes, setNotes] = useState("");
  const [giftRecipientName, setGiftRecipientName] = useState("");
  const [giftRecipientPhone, setGiftRecipientPhone] = useState("");
  const [quote, setQuote] = useState<Quote | null>(null);
  const [janitors, setJanitors] = useState<Janitor[]>([]);
  const [selectedJanitor, setSelectedJanitor] = useState("");
  const [loading, setLoading] = useState(false);
  const [findingJanitors, setFindingJanitors] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [draftKey, setDraftKey] = useState("");
  const [draftReady, setDraftReady] = useState(false);
  const service = useMemo(
    () =>
      services.find((item) => item.id === serviceId) ?? serviceById(serviceId),
    [serviceId, services],
  );
  const rooms = bedrooms + livingRooms + kitchens;

  useEffect(() => {
    if (isGift) return;
    setAddress((current) => current || profile?.address || "");
    setLandmark((current) => current || profile?.landmark || "");
  }, [isGift, profile?.address, profile?.landmark]);

  useEffect(() => {
    void api.services().then((result) => {
      if (result.data?.length) setServices(result.data);
    });
    const saved = window.localStorage.getItem("janco.booking.draft");
    if (!saved) {
      setDraftReady(true);
      return;
    }
    try {
      const draft = JSON.parse(saved) as Partial<Draft>;
      if (draft.serviceId) setServiceId(draft.serviceId);
      if (draft.bedrooms != null) setBedrooms(draft.bedrooms);
      if (draft.toilets != null) setToilets(draft.toilets);
      if (draft.livingRooms != null) setLivingRooms(draft.livingRooms);
      if (draft.kitchens != null) setKitchens(draft.kitchens);
      if (draft.clothesCount != null) setClothesCount(draft.clothesCount);
      if (draft.extras) setExtras(draft.extras);
      if (draft.entryMode) setEntryMode(draft.entryMode);
      if (draft.scanArea != null) setScanArea(draft.scanArea);
      if (draft.scanId) setScanId(draft.scanId);
      if (draft.date) setDate(draft.date);
      if (draft.time) setTime(draft.time);
      if (draft.frequency) setFrequency(draft.frequency);
      if (draft.occurrenceLimit) setOccurrenceLimit(draft.occurrenceLimit);
      const draftMatchesMode =
        typeof draft.isGift !== "boolean" ? !isGift : draft.isGift === isGift;
      if (draft.address && draftMatchesMode) setAddress(draft.address);
      if (draft.landmark && draftMatchesMode) setLandmark(draft.landmark);
      if (draft.access) setAccess(draft.access);
      if (draft.notes) setNotes(draft.notes);
      if (draft.janitorId) setSelectedJanitor(draft.janitorId);
      if (draft.isGift === isGift) {
        if (draft.giftRecipientName)
          setGiftRecipientName(draft.giftRecipientName);
        if (draft.giftRecipientPhone)
          setGiftRecipientPhone(draft.giftRecipientPhone);
      }
      if (draft.isGift) setIsGift(true);
    } catch {
      window.localStorage.removeItem("janco.booking.draft");
    }
    setDraftReady(true);
  }, [isGift]);

  useEffect(() => {
    const rebookId = params.get("rebook");
    if (!rebookId) return;
    void api.rebook(rebookId).then((result) => {
      if (!result.data) return;
      const draft = result.data;
      if (typeof draft.service_type === "string")
        setServiceId(draft.service_type);
      if (typeof draft.rooms === "number")
        setBedrooms(Math.max(0, draft.rooms - livingRooms - kitchens));
      if (typeof draft.toilets === "number") setToilets(draft.toilets);
      if (draft.extras && typeof draft.extras === "object")
        setExtras(draft.extras as Record<string, boolean>);
      if (typeof draft.area_m2 === "number") {
        setEntryMode("scan");
        setScanArea(draft.area_m2);
      }
      if (typeof draft.address === "string" && draft.address)
        setAddress(draft.address);
      if (typeof draft.landmark === "string" && draft.landmark)
        setLandmark(draft.landmark);
      if (typeof draft.notes === "string") setNotes(draft.notes);
      if (isGift || draft.is_gift) {
        if (draft.is_gift) setIsGift(true);
        if (typeof draft.gift_recipient_name === "string")
          setGiftRecipientName(draft.gift_recipient_name);
        if (typeof draft.gift_recipient_phone === "string")
          setGiftRecipientPhone(draft.gift_recipient_phone);
      }
    });
  }, [isGift, kitchens, livingRooms, params]);

  useEffect(() => {
    const stored = window.sessionStorage.getItem("janco.scan.result");
    if (!stored) return;
    try {
      const scan = JSON.parse(stored) as { area_m2?: number; scan_id?: string };
      if (scan.area_m2 && scan.area_m2 > 0) {
        setEntryMode("scan");
        setScanArea(scan.area_m2);
      }
      if (scan.scan_id) setScanId(scan.scan_id);
    } catch {
      window.sessionStorage.removeItem("janco.scan.result");
    }
  }, []);

  useEffect(() => {
    const key =
      window.localStorage.getItem("janco.booking.idempotency") ??
      (typeof crypto !== "undefined" && crypto.randomUUID
        ? crypto.randomUUID()
        : `${Date.now()}-${Math.random()}`);
    window.localStorage.setItem("janco.booking.idempotency", key);
    setDraftKey(key);
  }, []);

  useEffect(() => {
    if (!draftReady) return;
    const draft: Draft = {
      serviceId,
      bedrooms,
      toilets,
      livingRooms,
      kitchens,
      clothesCount,
      extras,
      entryMode,
      scanArea,
      scanId,
      date,
      time,
      frequency,
      occurrenceLimit,
      address,
      landmark,
      access,
      notes,
      janitorId: selectedJanitor,
      isGift,
      giftRecipientName,
      giftRecipientPhone,
    };
    window.localStorage.setItem("janco.booking.draft", JSON.stringify(draft));
  }, [
    draftReady,
    serviceId,
    bedrooms,
    toilets,
    livingRooms,
    kitchens,
    clothesCount,
    extras,
    entryMode,
    scanArea,
    scanId,
    date,
    time,
    frequency,
    occurrenceLimit,
    address,
    landmark,
    access,
    notes,
    selectedJanitor,
    isGift,
    giftRecipientName,
    giftRecipientPhone,
  ]);

  const calculate = async () => {
    setLoading(true);
    setError("");
    const result = await api.quote({
      service_type: backendServiceType(serviceId),
      rooms,
      toilets,
      clothes_count: serviceId === "laundry" ? clothesCount : 0,
      extras: Object.fromEntries(
        Object.entries(extras).filter(([, enabled]) => enabled),
      ),
      use_fixed: true,
      surge: "normal",
      address: address || null,
      landmark: landmark || null,
      scan_id: scanId || null,
      use_scan: entryMode === "scan",
      area_m2: scanId ? null : scanArea || null,
    });
    if (result.data) setQuote(result.data);
    else
      setError(
        result.error ??
          "We could not calculate your quote. Check your details and retry.",
      );
    setLoading(false);
  };

  useEffect(() => {
    const timer = window.setTimeout(() => void calculate(), 350);
    return () => window.clearTimeout(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [
    serviceId,
    bedrooms,
    toilets,
    livingRooms,
    kitchens,
    clothesCount,
    extras,
    entryMode,
    scanArea,
    scanId,
    address,
    landmark,
  ]);

  const findJanitors = () => {
    setFindingJanitors(true);
    setError("");
    if (!navigator.geolocation) {
      setFindingJanitors(false);
      setError(
        "Location is unavailable. JANCO can still dispatch a verified janitor for you.",
      );
      return;
    }
    navigator.geolocation.getCurrentPosition(
      async (position) => {
        const result = await api.nearby(
          position.coords.latitude,
          position.coords.longitude,
          backendServiceType(serviceId),
        );
        if (result.data) setJanitors(result.data);
        else
          setError(
            result.error ?? "No janitors are available for this time yet.",
          );
        setFindingJanitors(false);
      },
      () => {
        setFindingJanitors(false);
        setError(
          "Location permission was not granted. JANCO can dispatch a verified janitor automatically.",
        );
      },
    );
  };

  const next = () => {
    setError("");
    if (step === 0 && !serviceId)
      return setError("Select a service to continue.");
    if (step === 1 && entryMode === "scan" && scanArea <= 0)
      return setError(
        "Enter the measured area or use the JANCO mobile room scan first.",
      );
    if (step === 2 && (!date || !address.trim()))
      return setError("Choose a date and provide the service address.");
    if (
      step === 2 &&
      isGift &&
      (!giftRecipientName.trim() || !giftRecipientPhone.trim())
    )
      return setError("Add your friend’s name and phone number to continue.");
    if (step < steps.length - 1) setStep((current) => current + 1);
  };

  const submit = async () => {
    if (!quote || !draftKey) return;
    if (!navigator.onLine) {
      setError(
        "Booking and payment require an internet connection. Your draft is saved on this device.",
      );
      return;
    }
    setLoading(true);
    setError("");
    const result = await api.createBooking(
      {
        service_type: backendServiceType(serviceId),
        scheduled_date: date,
        scheduled_time: time,
        frequency,
        recurrence:
          frequency === "once" ? null : { occurrence_limit: occurrenceLimit },
        address: normalizePlainText(address, 300),
        landmark: normalizePlainText(landmark, 200),
        scan_id: scanId || null,
        notes: normalizePlainText(
          `${notes}${notes ? "\n" : ""}Access: ${access}`,
          1000,
          true,
        ),
        rooms,
        toilets,
        clothes_count: clothesCount,
        extras: Object.fromEntries(
          Object.entries(extras).filter(([, enabled]) => enabled),
        ),
        janitor_id: selectedJanitor || null,
        is_gift: isGift,
        gift_recipient_name: isGift
          ? normalizePlainText(giftRecipientName, 80)
          : null,
        gift_recipient_phone: isGift
          ? normalizePlainText(giftRecipientPhone, 20)
          : null,
        use_scan: entryMode === "scan",
        area_m2: scanId ? null : entryMode === "scan" ? scanArea : null,
        latitude: null,
        longitude: null,
      },
      draftKey,
    );
    if (!result.data?.job) {
      setError(
        result.error ??
          "We could not create the booking. No payment was started.",
      );
      setLoading(false);
      return;
    }
    const payment = await api.pay(
      result.data.job.id,
      safeCallbackUrl(),
      `${draftKey}:payment`,
    );
    if (payment.data?.authorization_url) {
      if (!isSafePaystackUrl(payment.data.authorization_url)) {
        setError(
          "Payment could not be opened because the checkout address was not trusted.",
        );
        setLoading(false);
        return;
      }
      window.localStorage.removeItem("janco.booking.draft");
      window.localStorage.removeItem("janco.booking.idempotency");
      window.location.assign(payment.data.authorization_url);
      return;
    }
    setMessage(
      "Booking created. Payment confirmation is available from your job status page.",
    );
    window.localStorage.removeItem("janco.booking.draft");
    window.localStorage.removeItem("janco.booking.idempotency");
    router.push(`/portal/jobs/${result.data.job.id}`);
  };

  const selected = janitors.find(
    (janitor) => (janitor.janitor_id ?? janitor.id) === selectedJanitor,
  );
  const displayedServices = services.length ? services : SERVICES;

  return (
    <div className="shell">
      <SiteNav portal active="Book" />
      <main className="container portal-main">
        <MobileHeader title={isGift ? "Gift a booking" : "Book a Service"} />
        <div className="eyebrow booking-eyebrow">
          {isGift ? "Gift a booking" : "Book a service"}
        </div>
        <h1 className="page-title">A cleaner space, without the guesswork.</h1>
        <p className="muted">
          Your quote stays visible while you choose the details that matter.
        </p>
        <div className="stepper stepper-centered" aria-label="Booking progress">
          {steps.map((name, index) => (
            <div
              className={`step ${index === step ? "active" : ""} ${index < step ? "done" : ""}`}
              key={name}
            >
              <b>{index < step ? <Check size={14} /> : index + 1}</b>
              {name}
            </div>
          ))}
        </div>
        <div className="portal-grid booking-layout">
          <section className="card booking-selection-card">
            {step === 0 && (
              <>
                <h2>What would you like help with?</h2>
                <p className="muted">
                  Choose a package. You can add extras after you tell us about
                  the space.
                </p>
                <div className="option-grid">
                  {displayedServices.map((item) => (
                    <button
                      type="button"
                      key={item.id}
                      className={`option ${serviceId === item.id ? "selected" : ""}`}
                      onClick={() => setServiceId(item.id)}
                    >
                      <strong>{item.name}</strong>
                      <span className="muted small">{item.description}</span>
                      <span
                        className="small"
                        style={{ display: "block", marginTop: 10 }}
                      >
                        Starting from {money(item.priceFrom)} · {item.duration}
                      </span>
                    </button>
                  ))}
                </div>
                <div className="card included-card">
                  <h3>What is included</h3>
                  <div className="check-list">
                    {service.inclusions.map((item) => (
                      <div className="check" key={item}>
                        <Check size={15} />
                        {item}
                      </div>
                    ))}
                  </div>
                  {service.exclusions.length > 0 && (
                    <p className="muted small" style={{ marginBottom: 0 }}>
                      Not included: {service.exclusions.join(" · ")}
                    </p>
                  )}
                </div>
              </>
            )}
            {step === 1 && (
              <>
                <h2>Tell us about your space</h2>
                <p className="muted">
                  Manual details work everywhere. If you have used JANCO Room
                  Scan, bring the measured area into this quote.
                </p>
                <div className="option-grid" style={{ marginBottom: 18 }}>
                  <button
                    type="button"
                    className={`option ${entryMode === "manual" ? "selected" : ""}`}
                    onClick={() => setEntryMode("manual")}
                  >
                    <strong>Manual entry</strong>
                    <span className="muted small">
                      Fast and reliable on any device.
                    </span>
                  </button>
                  <button
                    type="button"
                    className={`option ${entryMode === "scan" ? "selected" : ""}`}
                    onClick={() => setEntryMode("scan")}
                  >
                    <strong>
                      <ScanLine size={15} /> Room scan
                    </strong>
                    <span className="muted small">
                      Use the mobile app or enter its result.
                    </span>
                  </button>
                </div>
                {entryMode === "scan" && (
                  <div className="info-callout" style={{ marginBottom: 18 }}>
                    <ScanLine size={20} />
                    <div>
                      <strong>AI-assisted measurement</strong>
                      <div className="small">
                        The scan informs the quote; JANCO never charges from an
                        unexplainable estimate.
                      </div>
                      <label
                        className="field"
                        style={{ marginTop: 10, marginBottom: 0 }}
                        htmlFor="area"
                      >
                        <span>Measured area (m²)</span>
                        <input
                          id="area"
                          type="number"
                          min={1}
                          value={scanArea || ""}
                          onChange={(event) =>
                            setScanArea(Number(event.target.value))
                          }
                        />
                      </label>
                    </div>
                  </div>
                )}
                {serviceId === "laundry" ? (
                  <div className="form-grid">
                    <div className="field full">
                      <label htmlFor="clothes">Laundry items</label>
                      <input
                        id="clothes"
                        type="number"
                        min={1}
                        value={clothesCount}
                        onChange={(event) =>
                          setClothesCount(Number(event.target.value))
                        }
                      />
                    </div>
                  </div>
                ) : (
                  <div className="form-grid">
                    <div className="field">
                      <label htmlFor="bedrooms">Bedrooms</label>
                      <input
                        id="bedrooms"
                        type="number"
                        min={0}
                        value={bedrooms}
                        onChange={(event) =>
                          setBedrooms(Number(event.target.value))
                        }
                      />
                    </div>
                    <div className="field">
                      <label htmlFor="toilets">Bathrooms / toilets</label>
                      <input
                        id="toilets"
                        type="number"
                        min={0}
                        value={toilets}
                        onChange={(event) =>
                          setToilets(Number(event.target.value))
                        }
                      />
                    </div>
                    <div className="field">
                      <label htmlFor="living">Living rooms</label>
                      <input
                        id="living"
                        type="number"
                        min={0}
                        value={livingRooms}
                        onChange={(event) =>
                          setLivingRooms(Number(event.target.value))
                        }
                      />
                    </div>
                    <div className="field">
                      <label htmlFor="kitchen">Kitchens</label>
                      <input
                        id="kitchen"
                        type="number"
                        min={0}
                        value={kitchens}
                        onChange={(event) =>
                          setKitchens(Number(event.target.value))
                        }
                      />
                    </div>
                  </div>
                )}
                <h3 style={{ marginTop: 24 }}>Add extras</h3>
                <div className="check-list">
                  {service.extras
                    .filter((item) => item.available)
                    .map((item) => (
                      <label className="check choice-row" key={item.key}>
                        <span>
                          {item.label}
                          <small className="muted" style={{ display: "block" }}>
                            + {money(item.price)}
                            {item.pricing_mode === "per_item"
                              ? " per item"
                              : ""}
                          </small>
                        </span>
                        <input
                          type="checkbox"
                          checked={Boolean(extras[item.key])}
                          onChange={(event) =>
                            setExtras((current) => ({
                              ...current,
                              [item.key]: event.target.checked,
                            }))
                          }
                        />
                      </label>
                    ))}
                </div>
              </>
            )}
            {step === 2 && (
              <>
                <h2>When and where?</h2>
                <p className="muted">
                  A landmark and access note help your JANCO professional arrive
                  prepared.
                </p>
                {isGift && (
                  <div className="gift-recipient-card">
                    <div className="profile-card-heading">
                      <GiftIcon />
                      <h3>Gift recipient</h3>
                    </div>
                    <p className="muted small">
                      The purchaser pays for this booking. Your friend receives
                      the service at the address below.
                    </p>
                    <div className="form-grid">
                      <div className="field">
                        <label htmlFor="gift-recipient-name">
                          Friend’s name
                        </label>
                        <input
                          id="gift-recipient-name"
                          value={giftRecipientName}
                          onChange={(event) =>
                            setGiftRecipientName(event.target.value)
                          }
                          required
                        />
                      </div>
                      <div className="field">
                        <label htmlFor="gift-recipient-phone">
                          Friend’s phone
                        </label>
                        <input
                          id="gift-recipient-phone"
                          type="tel"
                          value={giftRecipientPhone}
                          onChange={(event) =>
                            setGiftRecipientPhone(event.target.value)
                          }
                          required
                        />
                      </div>
                    </div>
                  </div>
                )}
                <div className="form-grid">
                  <div className="field">
                    <label htmlFor="frequency">Frequency</label>
                    <select
                      id="frequency"
                      value={frequency}
                      onChange={(event) => setFrequency(event.target.value)}
                    >
                      <option value="once">Once-off</option>
                      <option value="weekly">Weekly</option>
                      <option value="biweekly">Every two weeks</option>
                      <option value="monthly">Monthly</option>
                    </select>
                  </div>
                  {frequency !== "once" && (
                    <div className="field">
                      <label htmlFor="occurrences">Number of visits</label>
                      <select
                        id="occurrences"
                        value={occurrenceLimit}
                        onChange={(event) =>
                          setOccurrenceLimit(Number(event.target.value))
                        }
                      >
                        <option value={2}>2 visits</option>
                        <option value={4}>4 visits</option>
                        <option value={8}>8 visits</option>
                        <option value={12}>12 visits</option>
                      </select>
                    </div>
                  )}
                  <div className="field">
                    <label htmlFor="date">Date</label>
                    <input
                      id="date"
                      type="date"
                      min={today()}
                      value={date}
                      onChange={(event) => setDate(event.target.value)}
                    />
                  </div>
                  <div className="field">
                    <label htmlFor="time">Arrival window</label>
                    <select
                      id="time"
                      value={time}
                      onChange={(event) => setTime(event.target.value)}
                    >
                      <option value="09:00">9:00am – 12:00pm</option>
                      <option value="12:00">12:00pm – 3:00pm</option>
                      <option value="15:00">3:00pm – 6:00pm</option>
                    </select>
                  </div>
                  <div className="field full">
                    <label htmlFor="address">
                      {isGift ? "Friend’s service address" : "Service address"}
                    </label>
                    <input
                      id="address"
                      placeholder="House number, street, area, city"
                      value={address}
                      onChange={(event) => setAddress(event.target.value)}
                    />
                  </div>
                  <div className="field full">
                    <label htmlFor="landmark">Nearby landmark</label>
                    <input
                      id="landmark"
                      placeholder="Gate colour, landmark, floor, call-on-arrival details"
                      value={landmark}
                      onChange={(event) => setLandmark(event.target.value)}
                    />
                  </div>
                  <div className="field full">
                    <label htmlFor="access">Access instructions</label>
                    <select
                      id="access"
                      value={access}
                      onChange={(event) => setAccess(event.target.value)}
                    >
                      <option>No special access instructions</option>
                      <option>I’ll provide an access code</option>
                      <option>Please call the gate on arrival</option>
                      <option>I’ll meet the JANCO professional outside</option>
                    </select>
                  </div>
                  <div className="field full">
                    <label htmlFor="notes">Anything else?</label>
                    <textarea
                      id="notes"
                      value={notes}
                      onChange={(event) => setNotes(event.target.value)}
                      placeholder="Fragile items, pets, preferences, or helpful context"
                    />
                  </div>
                </div>
              </>
            )}
            {step === 3 && (
              <>
                <h2>Review before you confirm</h2>
                <p className="muted">
                  We create the booking on JANCO, then take you to secure
                  Paystack checkout. Booking and payment are never completed
                  while offline.
                </p>
                <div className="check-list">
                  <div className="check">
                    <ShieldCheck size={18} />
                    <span>
                      <strong>{service.name}</strong>
                      <br />
                      <span className="muted small">
                        {rooms} space(s), {toilets} bathroom(s),{" "}
                        {address || "Address pending"}
                      </span>
                    </span>
                  </div>
                  <div className="check">
                    <MapPin size={18} />
                    <span>
                      <strong>
                        {date || "Date pending"} · {time}
                      </strong>
                      <br />
                      <span className="muted small">
                        {frequency === "once"
                          ? "Once-off"
                          : `Repeats ${frequency}`}{" "}
                        · {access}
                      </span>
                    </span>
                  </div>
                  {isGift && (
                    <div className="check">
                      <GiftIcon size={18} />
                      <span>
                        <strong>
                          Gift for {giftRecipientName || "your friend"}
                        </strong>
                        <br />
                        <span className="muted small">
                          {giftRecipientPhone || "Phone pending"} · Service at
                          the recipient’s address
                        </span>
                      </span>
                    </div>
                  )}
                </div>
                <div className="card review-matching-card">
                  <div className="toolbar" style={{ marginBottom: 8 }}>
                    <div>
                      <h3 style={{ marginBottom: 4 }}>
                        Choose a verified janitor
                      </h3>
                      <p className="muted small" style={{ margin: 0 }}>
                        You can select one when location permission is
                        available, or let intelligent dispatch match you fairly.
                      </p>
                    </div>
                    <UserRound size={22} />
                  </div>
                  <button
                    type="button"
                    className="btn ghost"
                    onClick={findJanitors}
                    disabled={findingJanitors}
                  >
                    {findingJanitors ? "Finding…" : "Show available janitors"}
                  </button>
                  {selected && (
                    <div className="trust-card" style={{ marginTop: 14 }}>
                      <div className="avatar">
                        {selected.full_name?.slice(0, 1) ?? "J"}
                      </div>
                      <div>
                        <strong>
                          {selected.full_name || "Verified JANCO janitor"}
                        </strong>
                        <div className="rating">
                          <Star size={14} fill="currentColor" />{" "}
                          {Number(selected.avg_rating ?? 0).toFixed(1)} ·
                          TrustScore{" "}
                          {Math.round(Number(selected.trust_score ?? 0))}
                        </div>
                        <div className="muted small">
                          {selected.is_verified
                            ? "Identity verified"
                            : "Eligible for dispatch"}{" "}
                          ·{" "}
                          {selected.distance_km
                            ? `${selected.distance_km.toFixed(1)} km away`
                            : "Availability confirmed"}
                        </div>
                      </div>
                    </div>
                  )}
                  {janitors.length > 0 && (
                    <div className="check-list" style={{ marginTop: 14 }}>
                      {janitors.map((janitor) => {
                        const id = janitor.janitor_id ?? janitor.id ?? "";
                        return (
                          <label className="check choice-row" key={id}>
                            <span className="trust-card">
                              <span className="avatar">
                                {janitor.full_name?.slice(0, 1) ?? "J"}
                              </span>
                              <span>
                                <strong>
                                  {janitor.full_name || "Verified janitor"}
                                </strong>
                                <br />
                                <span className="muted small">
                                  {janitor.is_verified
                                    ? "Verified"
                                    : "Eligible"}{" "}
                                  · ★{" "}
                                  {Number(janitor.avg_rating ?? 0).toFixed(1)} ·{" "}
                                  {janitor.distance_km?.toFixed(1) ?? "—"} km
                                </span>
                              </span>
                            </span>
                            <input
                              type="radio"
                              name="janitor"
                              checked={selectedJanitor === id}
                              onChange={() => {
                                setSelectedJanitor(id);
                                window.sessionStorage.setItem(
                                  "janco.selectedJanitor",
                                  id,
                                );
                              }}
                            />
                          </label>
                        );
                      })}
                    </div>
                  )}
                </div>
              </>
            )}
          </section>
          <aside className="card summary booking-summary">
            <div className="eyebrow">Live estimate</div>
            <h2 style={{ fontSize: 32 }}>{quote ? money(quote.total) : "—"}</h2>
            <p className="muted small">
              Calculated by JANCO’s server-side pricing engine.
            </p>
            <div className="summary-row">
              <span>Service base</span>
              <strong>{money(quote?.base_amount ?? 0)}</strong>
            </div>
            <div className="summary-row">
              <span>Extras</span>
              <strong>{money(quote?.extras_total ?? 0)}</strong>
            </div>
            <div className="summary-row">
              <span>Transport</span>
              <strong>{money(quote?.transport_fee ?? 0)}</strong>
            </div>
            <div className="summary-row">
              <span>Discount</span>
              <strong>
                {quote?.discount ? `-${money(quote.discount)}` : money(0)}
              </strong>
            </div>
            {quote?.price_adjustment ? (
              <div className="summary-row">
                <span>Pricing adjustment</span>
                <strong>
                  {quote.price_adjustment > 0
                    ? money(quote.price_adjustment)
                    : `-${money(Math.abs(quote.price_adjustment))}`}
                </strong>
              </div>
            ) : null}
            <div className="summary-row">
              <span>Estimated duration</span>
              <strong>
                {quote?.duration_hours
                  ? `${quote.duration_hours} hrs`
                  : service.duration}
              </strong>
            </div>
            <div className="summary-row">
              <span>Worker count</span>
              <strong>{quote?.workers ?? 1}</strong>
            </div>
            <div className="summary-total">
              <span>Total</span>
              <span>{quote ? money(quote.total) : "—"}</span>
            </div>
            {quote?.breakdown?.length ? (
              <details className="quote-breakdown">
                <summary>How this was calculated</summary>
                <div className="check-list">
                  {quote.breakdown.map((item, index) => (
                    <div className="check" key={`${item}-${index}`}>
                      {item}
                    </div>
                  ))}
                </div>
              </details>
            ) : null}
            {quote?.expires_at && (
              <p className="muted small">
                Estimate valid until{" "}
                {new Date(quote.expires_at).toLocaleTimeString([], {
                  hour: "numeric",
                  minute: "2-digit",
                })}
                .
              </p>
            )}
            <div className="sticky-actions">
              <ActionRow count={step === 0 ? 1 : 2}>
                {step > 0 && (
                  <button
                    className="btn ghost"
                    disabled={loading}
                    onClick={() => setStep((current) => current - 1)}
                  >
                    <ArrowLeft size={15} /> Back
                  </button>
                )}
                {step < 3 ? (
                  <button
                    className="btn primary"
                    disabled={loading}
                    onClick={next}
                  >
                    Continue <ArrowRight size={15} />
                  </button>
                ) : (
                  <button
                    className="btn secondary"
                    disabled={loading || !quote}
                    onClick={() => void submit()}
                  >
                    {loading ? "Securing…" : "Confirm & pay"}
                  </button>
                )}
              </ActionRow>
            </div>
            <ToastMessage message={error} />
            <ToastMessage message={message} kind="success" />
            <p className="muted small" style={{ marginBottom: 0 }}>
              <CircleHelp size={14} /> Need help?{" "}
              <a
                href="mailto:support@janco.app"
                style={{ textDecoration: "underline" }}
              >
                Contact support
              </a>
            </p>
          </aside>
        </div>
      </main>
    </div>
  );
}

export default function BookingPage() {
  return (
    <Protected>
      <BookingContent />
    </Protected>
  );
}
