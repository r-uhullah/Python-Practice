import { TESTIMONIALS, type ServiceId } from '../data/sparkcleanData';

interface TestimonialsSectionProps {
  onSelectService: (serviceId: ServiceId) => void;
}

export function TestimonialsSection({ onSelectService }: TestimonialsSectionProps) {
  return (
    <section id="testimonials" className="bg-white py-16 sm:py-24">
      <div className="mx-auto max-w-[1200px] px-4 sm:px-6 lg:px-8">
        <div className="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-12">
          <div className="max-w-2xl">
            <p className="text-xs sm:text-sm font-medium text-[#14532D] mb-2">
              Client Stories · Fictional Sample Reviews
            </p>
            <h2 className="font-display text-3xl sm:text-4xl font-bold tracking-tight text-neutral-950 text-balance">
              How recurring care changes the week.
            </h2>
          </div>
          <p className="text-xs sm:text-sm text-neutral-500 max-w-xs">
            The profiles below are fictional examples created to illustrate typical residential and
            small-business engagements.
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {TESTIMONIALS.map((item) => (
            <article
              key={item.id}
              className="flex flex-col justify-between bg-white rounded-xl border border-neutral-200 p-6 sm:p-7"
            >
              <div>
                {/* Unboxed metadata */}
                <div className="flex flex-wrap items-center gap-x-2 gap-y-1 text-xs text-neutral-500">
                  <span className="font-medium text-[#14532D]">{item.serviceLabel}</span>
                  <span aria-hidden="true">·</span>
                  <span>{item.cadence}</span>
                </div>

                <blockquote className="mt-4 text-sm sm:text-base leading-relaxed text-neutral-800">
                  “{item.quote}”
                </blockquote>
              </div>

              <div className="mt-6 pt-5 border-t border-neutral-100">
                <p className="text-xs font-medium text-[#14532D] mb-3">{item.outcome}</p>
                <div className="flex items-end justify-between gap-3">
                  <div>
                    <p className="font-display text-sm font-semibold text-neutral-950">
                      {item.name}
                    </p>
                    <p className="text-xs text-neutral-500 mt-0.5">
                      {item.role} · {item.location}
                    </p>
                  </div>

                  <button
                    type="button"
                    onClick={() => onSelectService(item.serviceId)}
                    className="text-xs font-medium text-neutral-700 hover:text-[#14532D] underline underline-offset-4 decoration-neutral-300 hover:decoration-[#14532D] transition-colors whitespace-nowrap shrink-0 cursor-pointer focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#14532D] rounded-sm"
                  >
                    Book similar
                  </button>
                </div>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
