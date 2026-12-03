import { ArrowRight } from 'lucide-react';
import { HERO_IMAGE } from '../data/sparkcleanData';
import { ImageWithFallback } from './ImageWithFallback';

interface HeroProps {
  onBookClick: () => void;
  onExploreServices: () => void;
}

const HERO_HIGHLIGHTS = [
  { label: 'Residential & Offices', detail: 'Homes, studios & storefronts' },
  { label: 'Non-Toxic Supplies', detail: 'Included on every visit' },
  { label: 'Upfront Flat Rates', detail: 'Scoped before we arrive' },
  { label: '60-Min Arrival Window', detail: 'Mon–Sat · Demo service hours' },
];

export function Hero({ onBookClick, onExploreServices }: HeroProps) {
  return (
    <section id="top" className="bg-white pt-10 pb-14 sm:pt-14 sm:pb-20 lg:pt-20 lg:pb-24">
      <div className="mx-auto max-w-[1200px] px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-12 items-center">
          {/* Left Editorial Column */}
          <div className="lg:col-span-5 flex flex-col items-start">
            <p className="text-xs sm:text-sm font-medium tracking-wide text-[#14532D] mb-4">
              Homes & Small Businesses · Demo Showcase
            </p>

            <h1 className="font-display text-[clamp(2.25rem,4.2vw,3.65rem)] font-bold leading-[1.08] tracking-tight text-neutral-950 text-balance">
              A Cleaner Space. A Better Day.
            </h1>

            <p className="mt-5 text-base sm:text-lg leading-relaxed text-neutral-600 max-w-prose">
              Dependable residential, office, and deep cleaning delivered by vetted teams using
              fragrance-free, surface-safe supplies—so you can focus on work and home instead of
              chores.
            </p>

            <div className="mt-8 flex flex-wrap items-center gap-4">
              <button
                type="button"
                onClick={onBookClick}
                className="inline-flex items-center justify-center gap-2 min-h-[44px] px-6 py-3 text-sm sm:text-base font-medium text-white bg-[#14532D] hover:bg-[#1B6639] active:bg-[#0A2817] rounded-lg transition-colors duration-150 whitespace-nowrap shrink-0 cursor-pointer focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#14532D] focus-visible:ring-offset-2"
              >
                <span>Book a Cleaning</span>
                <ArrowRight className="w-4 h-4" aria-hidden="true" />
              </button>

              <button
                type="button"
                onClick={onExploreServices}
                className="inline-flex items-center justify-center min-h-[44px] px-4 py-3 text-sm sm:text-base font-medium text-neutral-800 hover:text-[#14532D] underline underline-offset-4 decoration-neutral-300 hover:decoration-[#14532D] transition-colors duration-150 whitespace-nowrap shrink-0 cursor-pointer focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#14532D] focus-visible:ring-offset-2 rounded-lg"
              >
                Explore Services
              </button>
            </div>
          </div>

          {/* Right Hero Photography */}
          <div className="lg:col-span-7">
            <div className="overflow-hidden rounded-xl border border-neutral-200/80 bg-[#F4F8F5] aspect-[16/9]">
              <ImageWithFallback
                src={HERO_IMAGE.src}
                alt={HERO_IMAGE.alt}
                fallbackTitle="SparkClean Sunlit Interior"
                className="w-full h-full object-cover"
              />
            </div>
          </div>
        </div>

        {/* Full-Width Value Strip Below Split */}
        <div className="mt-12 sm:mt-16 pt-8 border-t border-neutral-200 grid grid-cols-2 lg:grid-cols-4 gap-6 sm:gap-8">
          {HERO_HIGHLIGHTS.map((item) => (
            <div key={item.label}>
              <p className="font-display text-sm sm:text-base font-semibold text-neutral-900">
                {item.label}
              </p>
              <p className="mt-1 text-xs sm:text-sm text-neutral-600">{item.detail}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
