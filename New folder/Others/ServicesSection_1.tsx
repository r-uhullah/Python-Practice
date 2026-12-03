import { useState } from 'react';
import { ArrowRight, Check, ChevronDown, ChevronUp } from 'lucide-react';
import { SERVICES, type ServiceId } from '../data/sparkcleanData';
import { ImageWithFallback } from './ImageWithFallback';

interface ServicesSectionProps {
  selectedService: ServiceId;
  onSelectService: (serviceId: ServiceId) => void;
}

type AudienceFilter = 'all' | 'homes' | 'business';

export function ServicesSection({
  selectedService,
  onSelectService,
}: ServicesSectionProps) {
  const [filter, setFilter] = useState<AudienceFilter>('all');
  const [expandedCards, setExpandedCards] = useState<Record<string, boolean>>({});

  const visibleServices = SERVICES.filter((service) => {
    if (filter === 'all') return true;
    return service.audience === filter || service.audience === 'both';
  });

  const toggleChecklist = (id: string) => {
    setExpandedCards((prev) => ({ ...prev, [id]: !prev[id] }));
  };

  return (
    <section id="services" className="bg-white py-16 sm:py-24 border-t border-neutral-100">
      <div className="mx-auto max-w-[1200px] px-4 sm:px-6 lg:px-8">
        {/* Section Header + Filter Controls */}
        <div className="flex flex-col md:flex-row md:items-end justify-between gap-6 mb-12">
          <div className="max-w-2xl">
            <p className="text-xs sm:text-sm font-medium text-[#14532D] mb-2">
              Our Cleaning Services
            </p>
            <h2 className="font-display text-3xl sm:text-4xl font-bold tracking-tight text-neutral-950 text-balance">
              Focused scopes for homes and working spaces.
            </h2>
            <p className="mt-3 text-base text-neutral-600 leading-relaxed">
              Every visit follows a documented room-by-room checklist. Choose the service level that
              fits your space, then customize frequency below.
            </p>
          </div>

          {/* Interactive Filter Tabs */}
          <div
            role="group"
            aria-label="Filter cleaning services by client type"
            className="inline-flex items-center gap-1 p-1 bg-neutral-100 rounded-lg self-start md:self-auto shrink-0"
          >
            {(
              [
                { id: 'all', label: 'All Services' },
                { id: 'homes', label: 'Homeowners' },
                { id: 'business', label: 'Small Businesses' },
              ] as const
            ).map((tab) => {
              const isActive = filter === tab.id;
              return (
                <button
                  key={tab.id}
                  type="button"
                  onClick={() => setFilter(tab.id)}
                  aria-pressed={isActive}
                  className={`px-3.5 py-2 text-xs sm:text-sm font-medium rounded-md transition-colors duration-150 whitespace-nowrap shrink-0 cursor-pointer focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#14532D] ${
                    isActive
                      ? 'bg-white text-neutral-950 shadow-xs'
                      : 'text-neutral-600 hover:text-neutral-950'
                  }`}
                >
                  {tab.label}
                </button>
              );
            })}
          </div>
        </div>

        {/* Service Cards Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {visibleServices.map((service) => {
            const isExpanded = !!expandedCards[service.id];
            const isCurrentlySelected = selectedService === service.id;

            return (
              <article
                key={service.id}
                className={`flex flex-col bg-white rounded-xl border transition-colors duration-150 overflow-hidden ${
                  isCurrentlySelected
                    ? 'border-[#14532D]'
                    : 'border-neutral-200 hover:border-neutral-300'
                }`}
              >
                {/* 4:3 Service Photograph */}
                <div className="aspect-[4/3] w-full overflow-hidden bg-[#F4F8F5] border-b border-neutral-100">
                  <ImageWithFallback
                    src={service.image}
                    alt={service.imageAlt}
                    fallbackTitle={service.title}
                    className="w-full h-full object-cover"
                  />
                </div>

                {/* Card Body */}
                <div className="flex flex-col flex-1 p-6 sm:p-7">
                  {/* Quiet Unboxed Metadata */}
                  <div className="flex flex-wrap items-center gap-x-2 gap-y-1 text-xs text-neutral-500">
                    <span>{service.audienceLabel}</span>
                    <span aria-hidden="true">·</span>
                    <span className="tabular-nums">{service.durationEstimate}</span>
                    <span aria-hidden="true">·</span>
                    <span className="tabular-nums font-medium text-[#14532D]">
                      From ${service.startingPrice} (sample)
                    </span>
                  </div>

                  <h3 className="mt-3 font-display text-xl sm:text-2xl font-semibold tracking-tight text-neutral-950">
                    {service.number}. {service.title}
                  </h3>

                  <p className="mt-2.5 text-sm sm:text-base leading-relaxed text-neutral-600">
                    {service.summary}
                  </p>

                  {/* Checklist Preview / Expandable Scope */}
                  <div className="mt-5 pt-5 border-t border-neutral-100">
                    <div className="flex items-center justify-between gap-2 mb-3">
                      <span className="text-xs font-semibold text-neutral-800">
                        Included Checklist
                      </span>
                      <button
                        type="button"
                        onClick={() => toggleChecklist(service.id)}
                        aria-expanded={isExpanded}
                        className="inline-flex items-center gap-1 text-xs font-medium text-[#14532D] hover:text-[#0A2817] cursor-pointer whitespace-nowrap shrink-0 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#14532D] rounded-sm"
                      >
                        <span>{isExpanded ? 'Fewer details' : 'View full scope'}</span>
                        {isExpanded ? (
                          <ChevronUp className="w-3.5 h-3.5" aria-hidden="true" />
                        ) : (
                          <ChevronDown className="w-3.5 h-3.5" aria-hidden="true" />
                        )}
                      </button>
                    </div>

                    <ul className="space-y-2.5">
                      {(isExpanded ? service.checklist : service.checklist.slice(0, 2)).map(
                        (item) => (
                          <li
                            key={item}
                            className="flex items-start gap-2.5 text-sm text-neutral-700 leading-snug"
                          >
                            <Check
                              className="w-4 h-4 text-[#14532D] shrink-0 mt-0.5"
                              aria-hidden="true"
                            />
                            <span>{item}</span>
                          </li>
                        )
                      )}
                    </ul>

                    {isExpanded && (
                      <p className="mt-4 text-xs text-neutral-500 leading-relaxed">
                        Best suited for: {service.idealFor}
                      </p>
                    )}
                  </div>

                  {/* Card Action */}
                  <div className="mt-auto pt-6">
                    <button
                      type="button"
                      onClick={() => onSelectService(service.id)}
                      className="w-full min-h-[44px] inline-flex items-center justify-center gap-2 px-5 py-2.5 text-sm font-medium rounded-lg border border-[#14532D] text-[#14532D] hover:bg-[#14532D] hover:text-white transition-colors duration-150 whitespace-nowrap shrink-0 cursor-pointer focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#14532D] focus-visible:ring-offset-2"
                    >
                      <span>Request {service.title}</span>
                      <ArrowRight className="w-4 h-4" aria-hidden="true" />
                    </button>
                  </div>
                </div>
              </article>
            );
          })}
        </div>
      </div>
    </section>
  );
}
