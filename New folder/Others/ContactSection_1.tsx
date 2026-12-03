import { useEffect, useState, type FormEvent } from 'react';
import { AlertCircle, CheckCircle2, Clock, Mail, MapPin, Phone } from 'lucide-react';
import {
  DEMO_CONTACT,
  FREQUENCY_OPTIONS,
  SERVICES,
  SPACE_SIZE_OPTIONS,
  calculateSampleEstimate,
  type FrequencyId,
  type ServiceId,
  type SpaceSizeId,
} from '../data/sparkcleanData';

interface ContactSectionProps {
  selectedService: ServiceId;
  onServiceChange: (serviceId: ServiceId) => void;
}

interface FormValues {
  name: string;
  email: string;
  phone: string;
  serviceId: ServiceId;
  frequencyId: FrequencyId;
  sizeId: SpaceSizeId;
  preferredDate: string;
  notes: string;
}

type FormErrors = Partial<Record<keyof FormValues, string>>;

interface SubmittedEnquiry extends FormValues {
  referenceId: string;
  estimateLow: number;
  estimateHigh: number;
}

function getDefaultDateString(): string {
  const date = new Date();
  date.setDate(date.getDate() + 2);
  return date.toISOString().split('T')[0];
}

function getTodayString(): string {
  return new Date().toISOString().split('T')[0];
}

function validateForm(values: FormValues): FormErrors {
  const errors: FormErrors = {};

  if (!values.name.trim() || values.name.trim().length < 2) {
    errors.name = 'Please enter your full name (at least 2 characters).';
  }

  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!values.email.trim() || !emailPattern.test(values.email.trim())) {
    errors.email = 'Please enter a valid email address (for example, name@domain.com).';
  }

  const digits = values.phone.replace(/\D/g, '');
  if (!values.phone.trim() || digits.length < 7) {
    errors.phone = 'Please enter a valid phone number with at least 7 digits.';
  }

  if (!values.preferredDate) {
    errors.preferredDate = 'Please select a preferred cleaning date.';
  } else if (values.preferredDate < getTodayString()) {
    errors.preferredDate = 'Preferred date cannot be in the past.';
  }

  return errors;
}

export function ContactSection({
  selectedService,
  onServiceChange,
}: ContactSectionProps) {
  const [values, setValues] = useState<FormValues>({
    name: '',
    email: '',
    phone: '',
    serviceId: selectedService,
    frequencyId: 'bi-weekly',
    sizeId: '2-3bed',
    preferredDate: getDefaultDateString(),
    notes: '',
  });

  const [touched, setTouched] = useState<Partial<Record<keyof FormValues, boolean>>>({});
  const [errors, setErrors] = useState<FormErrors>({});
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitted, setSubmitted] = useState<SubmittedEnquiry | null>(null);

  // Sync external service selection (e.g. clicking a service card CTA)
  useEffect(() => {
    setValues((prev) => ({
      ...prev,
      serviceId: selectedService,
      sizeId:
        selectedService === 'office' &&
        (prev.sizeId === 'studio-1bed' || prev.sizeId === '2-3bed' || prev.sizeId === '4plus-bed')
          ? 'small-office'
          : selectedService === 'residential' &&
              (prev.sizeId === 'small-office' || prev.sizeId === 'medium-office')
            ? '2-3bed'
            : prev.sizeId,
    }));
    setSubmitted(null);
  }, [selectedService]);

  const estimate = calculateSampleEstimate(
    values.serviceId,
    values.sizeId,
    values.frequencyId
  );

  const handleFieldChange = <K extends keyof FormValues>(field: K, value: FormValues[K]) => {
    const nextValues = { ...values, [field]: value };
    setValues(nextValues);

    if (field === 'serviceId') {
      onServiceChange(value as ServiceId);
    }

    if (touched[field]) {
      const nextErrors = validateForm(nextValues);
      setErrors((prev) => ({ ...prev, [field]: nextErrors[field] }));
    }
  };

  const handleBlur = (field: keyof FormValues) => {
    setTouched((prev) => ({ ...prev, [field]: true }));
    const nextErrors = validateForm(values);
    setErrors((prev) => ({ ...prev, [field]: nextErrors[field] }));
  };

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    const validationErrors = validateForm(values);
    setErrors(validationErrors);
    setTouched({
      name: true,
      email: true,
      phone: true,
      preferredDate: true,
    });

    if (Object.keys(validationErrors).length > 0) {
      return;
    }

    setIsSubmitting(true);
    window.setTimeout(() => {
      const randomNum = Math.floor(1000 + Math.random() * 9000);
      setSubmitted({
        ...values,
        referenceId: `SC-DEMO-${randomNum}`,
        estimateLow: estimate.low,
        estimateHigh: estimate.high,
      });
      setIsSubmitting(false);
    }, 300);
  };

  const handleReset = () => {
    setSubmitted(null);
    setValues({
      name: '',
      email: '',
      phone: '',
      serviceId: selectedService,
      frequencyId: 'bi-weekly',
      sizeId: selectedService === 'office' ? 'small-office' : '2-3bed',
      preferredDate: getDefaultDateString(),
      notes: '',
    });
    setTouched({});
    setErrors({});
  };

  const selectedServiceObj = SERVICES.find((s) => s.id === (submitted?.serviceId ?? values.serviceId));

  return (
    <section
      id="contact"
      className="bg-[#F6F8F6] py-16 sm:py-24 border-t border-neutral-200/70"
    >
      <div className="mx-auto max-w-[1200px] px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-16 items-start">
          {/* Left Column: Demo Contact Details */}
          <div className="lg:col-span-5">
            <p className="text-xs sm:text-sm font-medium text-[#14532D] mb-2">
              Book or Request an Estimate
            </p>
            <h2 className="font-display text-3xl sm:text-4xl font-bold tracking-tight text-neutral-950 text-balance">
              Tell us about your space.
            </h2>
            <p className="mt-4 text-base text-neutral-600 leading-relaxed">
              Share your property details and preferred date using the enquiry form. You’ll see a
              sample price range right away and receive a confirmation summary upon submission.
            </p>

            {/* Clearly Identified Demo Contact Details */}
            <div className="mt-8 pt-8 border-t border-neutral-200">
              <h3 className="font-display text-sm font-semibold text-neutral-900">
                Demo Contact Details (Placeholder Info)
              </h3>
              <p className="mt-1 text-xs text-neutral-500">
                These details are fictional placeholders for demonstration purposes only.
              </p>

              <dl className="mt-5 space-y-4 text-sm">
                <div className="flex items-start gap-3">
                  <Phone className="w-4 h-4 text-[#14532D] shrink-0 mt-0.5" aria-hidden="true" />
                  <div>
                    <dt className="sr-only">Demo Phone</dt>
                    <dd className="font-medium text-neutral-900 tabular-nums">
                      {DEMO_CONTACT.phone}{' '}
                      <span className="text-xs font-normal text-neutral-500">(Demo phone)</span>
                    </dd>
                  </div>
                </div>

                <div className="flex items-start gap-3">
                  <Mail className="w-4 h-4 text-[#14532D] shrink-0 mt-0.5" aria-hidden="true" />
                  <div>
                    <dt className="sr-only">Demo Email</dt>
                    <dd className="font-medium text-neutral-900">
                      {DEMO_CONTACT.email}{' '}
                      <span className="text-xs font-normal text-neutral-500">(Demo email)</span>
                    </dd>
                  </div>
                </div>

                <div className="flex items-start gap-3">
                  <MapPin className="w-4 h-4 text-[#14532D] shrink-0 mt-0.5" aria-hidden="true" />
                  <div>
                    <dt className="sr-only">Demo Office Address</dt>
                    <dd className="text-neutral-700">
                      <span className="font-medium text-neutral-900">{DEMO_CONTACT.address}</span>
                      <span className="block text-xs text-neutral-500">{DEMO_CONTACT.city}</span>
                    </dd>
                  </div>
                </div>

                <div className="flex items-start gap-3">
                  <Clock className="w-4 h-4 text-[#14532D] shrink-0 mt-0.5" aria-hidden="true" />
                  <div>
                    <dt className="sr-only">Demo Hours</dt>
                    <dd className="text-neutral-700">{DEMO_CONTACT.hours} (Demo hours)</dd>
                  </div>
                </div>
              </dl>
            </div>
          </div>

          {/* Right Column: Enquiry Form or Confirmation */}
          <div className="lg:col-span-7">
            <div className="bg-white rounded-xl border border-neutral-200 p-6 sm:p-8 lg:p-10">
              {submitted ? (
                <div role="status" aria-live="polite" className="py-2">
                  <div className="flex items-center gap-3 text-[#14532D]">
                    <CheckCircle2 className="w-6 h-6 shrink-0" aria-hidden="true" />
                    <span className="text-sm font-semibold">
                      Demo Enquiry Received · Reference{' '}
                      <span className="tabular-nums">{submitted.referenceId}</span>
                    </span>
                  </div>

                  <h3 className="mt-4 font-display text-2xl font-bold text-neutral-950">
                    Thank you, {submitted.name}.
                  </h3>
                  <p className="mt-2 text-sm sm:text-base text-neutral-600 leading-relaxed">
                    Your booking request has been recorded in this demo session. Because SparkClean
                    is a fictional showcase, no real email or booking dispatch was sent.
                  </p>

                  <dl className="mt-6 border-t border-b border-neutral-200 divide-y divide-neutral-100 text-sm">
                    <div className="py-3 flex justify-between gap-4">
                      <dt className="text-neutral-500">Service</dt>
                      <dd className="font-medium text-neutral-900 text-right">
                        {selectedServiceObj?.title}
                      </dd>
                    </div>
                    <div className="py-3 flex justify-between gap-4">
                      <dt className="text-neutral-500">Cadence & Size</dt>
                      <dd className="font-medium text-neutral-900 text-right">
                        {FREQUENCY_OPTIONS.find((f) => f.id === submitted.frequencyId)?.label} ·{' '}
                        {SPACE_SIZE_OPTIONS.find((s) => s.id === submitted.sizeId)?.label}
                      </dd>
                    </div>
                    <div className="py-3 flex justify-between gap-4">
                      <dt className="text-neutral-500">Preferred Date</dt>
                      <dd className="font-medium text-neutral-900 tabular-nums text-right">
                        {submitted.preferredDate}
                      </dd>
                    </div>
                    <div className="py-3 flex justify-between gap-4">
                      <dt className="text-neutral-500">Contact</dt>
                      <dd className="font-medium text-neutral-900 text-right">
                        {submitted.email} · {submitted.phone}
                      </dd>
                    </div>
                    <div className="py-3 flex justify-between gap-4">
                      <dt className="text-neutral-500">Sample Estimate Range</dt>
                      <dd className="font-semibold text-[#14532D] tabular-nums text-right">
                        ${submitted.estimateLow} – ${submitted.estimateHigh}
                      </dd>
                    </div>
                  </dl>

                  <div className="mt-7 flex flex-wrap items-center gap-3">
                    <button
                      type="button"
                      onClick={() => setSubmitted(null)}
                      className="min-h-[44px] px-5 py-2.5 text-sm font-medium text-white bg-[#14532D] hover:bg-[#1B6639] rounded-lg transition-colors cursor-pointer whitespace-nowrap"
                    >
                      Edit Details
                    </button>
                    <button
                      type="button"
                      onClick={handleReset}
                      className="min-h-[44px] px-5 py-2.5 text-sm font-medium text-neutral-700 border border-neutral-300 hover:border-neutral-400 hover:text-neutral-950 rounded-lg transition-colors cursor-pointer whitespace-nowrap"
                    >
                      Submit Another Enquiry
                    </button>
                  </div>
                </div>
              ) : (
                <form onSubmit={handleSubmit} noValidate className="space-y-6">
                  {/* Live Sample Estimate Bar */}
                  <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 pb-5 border-b border-neutral-100">
                    <div>
                      <p className="text-xs font-medium text-neutral-500">
                        Sample Demo Estimate ({selectedServiceObj?.title})
                      </p>
                      <p className="text-xs text-neutral-400">
                        Updates automatically based on service, size, and cadence
                      </p>
                    </div>
                    <p className="font-display text-2xl font-bold text-[#14532D] tabular-nums">
                      ${estimate.low} – ${estimate.high}
                    </p>
                  </div>

                  {/* Service Selection Buttons */}
                  <div>
                    <label className="block text-sm font-medium text-neutral-900 mb-2">
                      Service Type
                    </label>
                    <div className="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
                      {SERVICES.map((service) => {
                        const isSelected = values.serviceId === service.id;
                        return (
                          <button
                            key={service.id}
                            type="button"
                            onClick={() => handleFieldChange('serviceId', service.id)}
                            aria-pressed={isSelected}
                            className={`min-h-[44px] px-3.5 py-2.5 text-sm font-medium rounded-lg border text-center transition-colors duration-150 whitespace-nowrap cursor-pointer focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#14532D] ${
                              isSelected
                                ? 'bg-[#14532D] border-[#14532D] text-white'
                                : 'bg-white border-neutral-200 text-neutral-700 hover:border-neutral-300 hover:text-neutral-950'
                            }`}
                          >
                            {service.title}
                          </button>
                        );
                      })}
                    </div>
                  </div>

                  {/* Frequency & Space Size */}
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                      <label
                        htmlFor="enquiry-frequency"
                        className="block text-sm font-medium text-neutral-900 mb-1.5"
                      >
                        Frequency
                      </label>
                      <select
                        id="enquiry-frequency"
                        value={values.frequencyId}
                        onChange={(e) =>
                          handleFieldChange('frequencyId', e.target.value as FrequencyId)
                        }
                        className="w-full min-h-[44px] rounded-lg border border-neutral-300 bg-white px-3.5 py-2.5 text-sm text-neutral-900 focus:border-[#14532D] focus:outline-none focus:ring-2 focus:ring-[#14532D]/20"
                      >
                        {FREQUENCY_OPTIONS.map((freq) => (
                          <option key={freq.id} value={freq.id}>
                            {freq.label}
                          </option>
                        ))}
                      </select>
                    </div>

                    <div>
                      <label
                        htmlFor="enquiry-size"
                        className="block text-sm font-medium text-neutral-900 mb-1.5"
                      >
                        Property Size
                      </label>
                      <select
                        id="enquiry-size"
                        value={values.sizeId}
                        onChange={(e) => handleFieldChange('sizeId', e.target.value as SpaceSizeId)}
                        className="w-full min-h-[44px] rounded-lg border border-neutral-300 bg-white px-3.5 py-2.5 text-sm text-neutral-900 focus:border-[#14532D] focus:outline-none focus:ring-2 focus:ring-[#14532D]/20"
                      >
                        {SPACE_SIZE_OPTIONS.map((sz) => (
                          <option key={sz.id} value={sz.id}>
                            {sz.label}
                          </option>
                        ))}
                      </select>
                    </div>
                  </div>

                  {/* Contact Name & Preferred Date */}
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                      <label
                        htmlFor="enquiry-name"
                        className="block text-sm font-medium text-neutral-900 mb-1.5"
                      >
                        Full Name <span className="text-[#14532D]">*</span>
                      </label>
                      <input
                        id="enquiry-name"
                        type="text"
                        autoComplete="name"
                        placeholder="Alex Taylor"
                        value={values.name}
                        onChange={(e) => handleFieldChange('name', e.target.value)}
                        onBlur={() => handleBlur('name')}
                        aria-invalid={Boolean(errors.name)}
                        aria-describedby={errors.name ? 'error-name' : undefined}
                        className={`w-full min-h-[44px] rounded-lg border px-3.5 py-2.5 text-sm text-neutral-900 placeholder:text-neutral-400 focus:outline-none focus:ring-2 ${
                          errors.name
                            ? 'border-red-600 focus:border-red-600 focus:ring-red-600/20'
                            : 'border-neutral-300 focus:border-[#14532D] focus:ring-[#14532D]/20'
                        }`}
                      />
                      {errors.name && (
                        <p
                          id="error-name"
                          className="mt-1.5 flex items-center gap-1.5 text-xs text-red-700"
                        >
                          <AlertCircle className="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                          <span>{errors.name}</span>
                        </p>
                      )}
                    </div>

                    <div>
                      <label
                        htmlFor="enquiry-date"
                        className="block text-sm font-medium text-neutral-900 mb-1.5"
                      >
                        Preferred Date <span className="text-[#14532D]">*</span>
                      </label>
                      <input
                        id="enquiry-date"
                        type="date"
                        min={getTodayString()}
                        value={values.preferredDate}
                        onChange={(e) => handleFieldChange('preferredDate', e.target.value)}
                        onBlur={() => handleBlur('preferredDate')}
                        aria-invalid={Boolean(errors.preferredDate)}
                        aria-describedby={errors.preferredDate ? 'error-date' : undefined}
                        className={`w-full min-h-[44px] rounded-lg border px-3.5 py-2.5 text-sm text-neutral-900 tabular-nums focus:outline-none focus:ring-2 ${
                          errors.preferredDate
                            ? 'border-red-600 focus:border-red-600 focus:ring-red-600/20'
                            : 'border-neutral-300 focus:border-[#14532D] focus:ring-[#14532D]/20'
                        }`}
                      />
                      {errors.preferredDate && (
                        <p
                          id="error-date"
                          className="mt-1.5 flex items-center gap-1.5 text-xs text-red-700"
                        >
                          <AlertCircle className="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                          <span>{errors.preferredDate}</span>
                        </p>
                      )}
                    </div>
                  </div>

                  {/* Email & Phone */}
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                    <div>
                      <label
                        htmlFor="enquiry-email"
                        className="block text-sm font-medium text-neutral-900 mb-1.5"
                      >
                        Email Address <span className="text-[#14532D]">*</span>
                      </label>
                      <input
                        id="enquiry-email"
                        type="email"
                        autoComplete="email"
                        placeholder="alex@example.com"
                        value={values.email}
                        onChange={(e) => handleFieldChange('email', e.target.value)}
                        onBlur={() => handleBlur('email')}
                        aria-invalid={Boolean(errors.email)}
                        aria-describedby={errors.email ? 'error-email' : undefined}
                        className={`w-full min-h-[44px] rounded-lg border px-3.5 py-2.5 text-sm text-neutral-900 placeholder:text-neutral-400 focus:outline-none focus:ring-2 ${
                          errors.email
                            ? 'border-red-600 focus:border-red-600 focus:ring-red-600/20'
                            : 'border-neutral-300 focus:border-[#14532D] focus:ring-[#14532D]/20'
                        }`}
                      />
                      {errors.email && (
                        <p
                          id="error-email"
                          className="mt-1.5 flex items-center gap-1.5 text-xs text-red-700"
                        >
                          <AlertCircle className="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                          <span>{errors.email}</span>
                        </p>
                      )}
                    </div>

                    <div>
                      <label
                        htmlFor="enquiry-phone"
                        className="block text-sm font-medium text-neutral-900 mb-1.5"
                      >
                        Phone Number <span className="text-[#14532D]">*</span>
                      </label>
                      <input
                        id="enquiry-phone"
                        type="tel"
                        autoComplete="tel"
                        placeholder="(555) 019-2834"
                        value={values.phone}
                        onChange={(e) => handleFieldChange('phone', e.target.value)}
                        onBlur={() => handleBlur('phone')}
                        aria-invalid={Boolean(errors.phone)}
                        aria-describedby={errors.phone ? 'error-phone' : undefined}
                        className={`w-full min-h-[44px] rounded-lg border px-3.5 py-2.5 text-sm text-neutral-900 placeholder:text-neutral-400 focus:outline-none focus:ring-2 ${
                          errors.phone
                            ? 'border-red-600 focus:border-red-600 focus:ring-red-600/20'
                            : 'border-neutral-300 focus:border-[#14532D] focus:ring-[#14532D]/20'
                        }`}
                      />
                      {errors.phone && (
                        <p
                          id="error-phone"
                          className="mt-1.5 flex items-center gap-1.5 text-xs text-red-700"
                        >
                          <AlertCircle className="w-3.5 h-3.5 shrink-0" aria-hidden="true" />
                          <span>{errors.phone}</span>
                        </p>
                      )}
                    </div>
                  </div>

                  {/* Notes */}
                  <div>
                    <label
                      htmlFor="enquiry-notes"
                      className="block text-sm font-medium text-neutral-900 mb-1.5"
                    >
                      Notes or Access Preferences{' '}
                      <span className="font-normal text-neutral-500">(Optional)</span>
                    </label>
                    <textarea
                      id="enquiry-notes"
                      rows={3}
                      placeholder="Pets at home, marble countertops, keypad entry, or priority rooms..."
                      value={values.notes}
                      onChange={(e) => handleFieldChange('notes', e.target.value)}
                      className="w-full rounded-lg border border-neutral-300 px-3.5 py-2.5 text-sm text-neutral-900 placeholder:text-neutral-400 focus:border-[#14532D] focus:outline-none focus:ring-2 focus:ring-[#14532D]/20"
                    />
                  </div>

                  {/* Submit Button */}
                  <div className="pt-2 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                    <p className="text-xs text-neutral-500">
                      Demo enquiry form—submits locally with instant confirmation.
                    </p>
                    <button
                      type="submit"
                      disabled={isSubmitting}
                      className="min-h-[44px] px-7 py-3 text-sm font-medium text-white bg-[#14532D] hover:bg-[#1B6639] active:bg-[#0A2817] disabled:opacity-60 rounded-lg transition-colors duration-150 whitespace-nowrap shrink-0 cursor-pointer focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#14532D] focus-visible:ring-offset-2"
                    >
                      {isSubmitting ? 'Submitting...' : 'Request Cleaning Estimate'}
                    </button>
                  </div>
                </form>
              )}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
