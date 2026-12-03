export type ServiceId = 'residential' | 'office' | 'deep';

export type FrequencyId = 'one-time' | 'weekly' | 'bi-weekly' | 'monthly';

export type SpaceSizeId =
  | 'studio-1bed'
  | '2-3bed'
  | '4plus-bed'
  | 'small-office'
  | 'medium-office';

export interface ServiceItem {
  id: ServiceId;
  number: string;
  title: string;
  audience: 'homes' | 'business' | 'both';
  audienceLabel: string;
  summary: string;
  durationEstimate: string;
  startingPrice: number;
  image: string;
  imageAlt: string;
  checklist: string[];
  idealFor: string;
}

export interface WhyChooseUsItem {
  number: string;
  title: string;
  description: string;
}

export interface TestimonialItem {
  id: string;
  name: string;
  role: string;
  location: string;
  serviceId: ServiceId;
  serviceLabel: string;
  cadence: string;
  quote: string;
  outcome: string;
}

export const HERO_IMAGE = {
  src: '/src/assets/images/hero_clean_living_1795081130802.jpg',
  alt: 'Sunlit modern living room and open kitchen with clean oak hardwood floors, linen sofa, and indoor greenery',
};

export const SERVICES: ServiceItem[] = [
  {
    id: 'residential',
    number: '01',
    title: 'Residential Cleaning',
    audience: 'homes',
    audienceLabel: 'Apartments & Homes',
    summary:
      'Consistent weekly, bi-weekly, or one-time upkeep for kitchens, bathrooms, bedrooms, and living areas so your home feels calm when you walk in.',
    durationEstimate: '2.5 – 4 hrs',
    startingPrice: 145,
    image: '/src/assets/images/service_residential_1795081130385.jpg',
    imageAlt: 'Bright minimalist residential kitchen with gleaming white quartz countertops and folded linen towels',
    checklist: [
      'Sanitize kitchen countertops, sink, stovetop, and appliance exteriors',
      'Scrub and disinfect showers, tubs, toilets, mirrors, and vanities',
      'Vacuum carpets and damp-mop hardwood, tile, and stone flooring',
      'Dust baseboards, window sills, shelving, and high-touch switches',
    ],
    idealFor: 'Busy households seeking the same trusted crew every visit.',
  },
  {
    id: 'office',
    number: '02',
    title: 'Office Cleaning',
    audience: 'business',
    audienceLabel: 'Studios & Small Businesses',
    summary:
      'Quiet early-morning or evening care for studios, client-facing offices, and boutique retail spaces—keeping workstations and meeting rooms guest-ready.',
    durationEstimate: '2 – 3.5 hrs',
    startingPrice: 190,
    image: '/src/assets/images/service_office_1795081130133.jpg',
    imageAlt: 'Spotless contemporary small business office workspace with pale oak table and glass partitions',
    checklist: [
      'Wipe desks, conference tables, reception counters, and shared touchpoints',
      'Clean glass partition doors and entryway fingerprints without streaks',
      'Restock and sanitize restrooms, breakroom sinks, and coffee stations',
      'Empty waste and recycling bins and vacuum or mop high-traffic lanes',
    ],
    idealFor: 'Teams of 5 to 40 people needing dependable after-hours service.',
  },
  {
    id: 'deep',
    number: '03',
    title: 'Deep Cleaning',
    audience: 'both',
    audienceLabel: 'Seasonal & Move-In Resets',
    summary:
      'A top-to-bottom reset covering built-up grime, interior appliances, trim work, and hard-to-reach corners before a move, event, or new season.',
    durationEstimate: '4.5 – 7 hrs',
    startingPrice: 290,
    image: '/src/assets/images/service_deep_clean_1795081130953.jpg',
    imageAlt: 'Pristine minimalist bathroom vanity with marble countertop, brushed fixtures, and crisp white towels',
    checklist: [
      'Hand-wipe baseboards, door frames, cabinet fronts, and ceiling fans',
      'Detail inside oven, refrigerator shelves, microwave, and range hood',
      'Descale faucets, shower glass, and scrub tile grout lines',
      'Clean window tracks, interior sills, vents, and under-furniture edges',
    ],
    idealFor: 'First-time bookings, move-in/move-out turnovers, and spring resets.',
  },
];

export const WHY_CHOOSE_US: WhyChooseUsItem[] = [
  {
    number: '01',
    title: 'Vetted, Consistent Cleaning Teams',
    description:
      'Every team member completes a background check and hands-on surface care training. Whenever possible, we assign the same two-person crew so they learn the layout and preferences of your space.',
  },
  {
    number: '02',
    title: 'Non-Toxic, Surface-Safe Supplies',
    description:
      'We arrive stocked with low-VOC, fragrance-free solutions formulated for sealed hardwood, natural stone, stainless steel, and matte cabinetry—safe around children, pets, and sensitive workspaces.',
  },
  {
    number: '03',
    title: 'Transparent Flat-Rate Estimates',
    description:
      'Pricing is scoped upfront by room count or square footage and confirmed before we start. You receive a clear checklist of what is included with zero surprise hourly overages.',
  },
  {
    number: '04',
    title: 'Dependable Windows & Easy Rescheduling',
    description:
      'Choose a 60-minute arrival window that fits your workday or family routine. Receive a reminder 24 hours ahead and reschedule online or by phone without penalty.',
  },
];

export const TESTIMONIALS: TestimonialItem[] = [
  {
    id: 't1',
    name: 'Hannah Morales',
    role: 'Homeowner (Fictional Customer)',
    location: 'Maplewood Neighborhood',
    serviceId: 'residential',
    serviceLabel: 'Residential Cleaning',
    cadence: 'Bi-weekly · 3-bedroom home',
    quote:
      'Before SparkClean, our Saturdays disappeared into scrubbing bathrooms and mopping the kitchen. Switching to a bi-weekly Thursday visit with the same two-person crew means we step into a completely reset home before the weekend even starts.',
    outcome: 'Reclaimed 4+ hours every weekend',
  },
  {
    id: 't2',
    name: 'David Okafor',
    role: 'Operations Lead, Northside Design Co. (Fictional Client)',
    location: 'Downtown Studio',
    serviceId: 'office',
    serviceLabel: 'Office Cleaning',
    cadence: 'Twice weekly · 2,400 sq ft studio',
    quote:
      'Our glass conference room and shared kitchenette used to look worn right before morning client reviews. SparkClean handles our studio twice a week after 6 PM, and our team walks into spotless desks and fresh break areas every morning.',
    outcome: 'Zero staff time spent on studio upkeep',
  },
  {
    id: 't3',
    name: 'Claire Lindqvist',
    role: 'Property Coordinator, Alder Street Flats (Fictional Client)',
    location: 'West End',
    serviceId: 'deep',
    serviceLabel: 'Deep Cleaning',
    cadence: 'Turnover deep cleans · Multi-unit',
    quote:
      'Coordinating separate cleaners for ovens, grout, and baseboards during apartment turnovers used to delay new tenant move-ins. SparkClean completes the full checklist in a single scheduled block so every unit is inspection-ready on time.',
    outcome: 'Single-day move-in readiness',
  },
];

export const DEMO_CONTACT = {
  phone: '(555) 014-8920',
  email: 'hello@sparkclean.example',
  address: '742 Evergreen Terrace, Suite 210',
  city: 'Portland, OR 97205 (Demo Address)',
  hours: 'Mon – Sat, 7:30 AM – 6:30 PM',
};

export const SPACE_SIZE_OPTIONS: { id: SpaceSizeId; label: string; multiplier: number }[] = [
  { id: 'studio-1bed', label: 'Studio / 1 Bedroom', multiplier: 1.0 },
  { id: '2-3bed', label: '2 – 3 Bedrooms', multiplier: 1.3 },
  { id: '4plus-bed', label: '4+ Bedrooms', multiplier: 1.65 },
  { id: 'small-office', label: 'Small Office (Under 2,000 sq ft)', multiplier: 1.2 },
  { id: 'medium-office', label: 'Medium Office (2,000 – 5,000 sq ft)', multiplier: 1.75 },
];

export const FREQUENCY_OPTIONS: { id: FrequencyId; label: string; discount: number }[] = [
  { id: 'one-time', label: 'One-Time', discount: 1.0 },
  { id: 'weekly', label: 'Weekly (15% off)', discount: 0.85 },
  { id: 'bi-weekly', label: 'Bi-Weekly (10% off)', discount: 0.9 },
  { id: 'monthly', label: 'Monthly (5% off)', discount: 0.95 },
];

export function calculateSampleEstimate(
  serviceId: ServiceId,
  sizeId: SpaceSizeId,
  frequencyId: FrequencyId
): { low: number; high: number } {
  const service = SERVICES.find((s) => s.id === serviceId) ?? SERVICES[0];
  const size = SPACE_SIZE_OPTIONS.find((sz) => sz.id === sizeId) ?? SPACE_SIZE_OPTIONS[1];
  const freq = FREQUENCY_OPTIONS.find((f) => f.id === frequencyId) ?? FREQUENCY_OPTIONS[2];

  const base = service.startingPrice * size.multiplier * freq.discount;
  const low = Math.round(base / 5) * 5;
  const high = Math.round((base * 1.18) / 5) * 5;
  return { low, high };
}
