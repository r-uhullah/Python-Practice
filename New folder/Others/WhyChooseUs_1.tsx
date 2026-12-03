import { ArrowRight } from 'lucide-react';
import { WHY_CHOOSE_US } from '../data/sparkcleanData';

interface WhyChooseUsProps {
  onBookClick: () => void;
}

export function WhyChooseUs({ onBookClick }: WhyChooseUsProps) {
  return (
    <section
      id="why-us"
      className="bg-[#F6F8F6] py-16 sm:py-24 border-y border-neutral-200/70"
    >
      <div className="mx-auto max-w-[1200px] px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-16 items-start">
          {/* Left Sticky Editorial Column */}
          <div className="lg:col-span-5 lg:sticky lg:top-24">
            <p className="text-xs sm:text-sm font-medium text-[#14532D] mb-2">
              Why Choose SparkClean
            </p>
            <h2 className="font-display text-3xl sm:text-4xl font-bold tracking-tight text-neutral-950 text-balance">
              Built on consistency, not guesswork.
            </h2>
            <p className="mt-4 text-base text-neutral-600 leading-relaxed">
              Reliable cleaning comes down to clear checklists, the right supplies for your
              surfaces, and teams who show up within the promised window. No hidden fees, no
              rushed shortcuts.
            </p>

            <div className="mt-8">
              <button
                type="button"
                onClick={onBookClick}
                className="inline-flex items-center justify-center gap-2 min-h-[44px] px-6 py-3 text-sm font-medium text-white bg-[#14532D] hover:bg-[#1B6639] active:bg-[#0A2817] rounded-lg transition-colors duration-150 whitespace-nowrap shrink-0 cursor-pointer focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#14532D] focus-visible:ring-offset-2"
              >
                <span>Get a Custom Estimate</span>
                <ArrowRight className="w-4 h-4" aria-hidden="true" />
              </button>
            </div>
          </div>

          {/* Right Numbered Pillars List */}
          <div className="lg:col-span-7">
            <div className="divide-y divide-neutral-200 border-t border-b border-neutral-200">
              {WHY_CHOOSE_US.map((pillar) => (
                <div
                  key={pillar.number}
                  className="py-7 sm:py-8 grid grid-cols-1 sm:grid-cols-12 gap-3 sm:gap-6 items-start"
                >
                  <div className="sm:col-span-2">
                    <span className="font-display text-sm font-semibold tabular-nums text-[#14532D]">
                      {pillar.number}.
                    </span>
                  </div>
                  <div className="sm:col-span-10">
                    <h3 className="font-display text-lg sm:text-xl font-semibold text-neutral-950">
                      {pillar.title}
                    </h3>
                    <p className="mt-2 text-sm sm:text-base text-neutral-600 leading-relaxed">
                      {pillar.description}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
