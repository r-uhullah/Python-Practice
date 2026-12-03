import { ArrowUp } from 'lucide-react';
import { DEMO_CONTACT, type ServiceId } from '../data/sparkcleanData';

interface FooterProps {
  onSelectService: (serviceId: ServiceId) => void;
}

export function Footer({ onSelectService }: FooterProps) {
  const scrollToSection = (selector: string) => {
    const el = document.querySelector(selector);
    if (el) {
      el.scrollIntoView({ behavior: 'smooth' });
    }
  };

  return (
    <footer className="bg-white border-t border-neutral-200 pt-14 pb-10">
      <div className="mx-auto max-w-[1200px] px-4 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 md:grid-cols-12 gap-10 pb-12 border-b border-neutral-200">
          {/* Brand Summary */}
          <div className="md:col-span-5">
            <a
              href="#top"
              onClick={(e) => {
                e.preventDefault();
                scrollToSection('#top');
              }}
              className="font-display text-lg font-bold tracking-tight text-neutral-900 inline-block focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[#14532D] rounded-sm"
            >
              Spark<span className="text-[#14532D]">Clean</span>
            </a>
            <p className="mt-3 text-sm text-neutral-600 leading-relaxed max-w-sm">
              Thoughtful, reliable cleaning services for homeowners and small businesses.
            </p>
            <p className="mt-3 text-xs text-neutral-500 max-w-sm">
              Portfolio demonstration website. SparkClean is a fictional cleaning brand and all
              contact details and client stories are placeholders.
            </p>
          </div>

          {/* Navigation Links */}
          <div className="md:col-span-2">
            <h3 className="font-display text-sm font-semibold text-neutral-900 mb-3">Company</h3>
            <ul className="space-y-2.5 text-sm text-neutral-600">
              <li>
                <a
                  href="#services"
                  onClick={(e) => {
                    e.preventDefault();
                    scrollToSection('#services');
                  }}
                  className="hover:text-[#14532D] transition-colors"
                >
                  Services
                </a>
              </li>
              <li>
                <a
                  href="#why-us"
                  onClick={(e) => {
                    e.preventDefault();
                    scrollToSection('#why-us');
                  }}
                  className="hover:text-[#14532D] transition-colors"
                >
                  Why SparkClean
                </a>
              </li>
              <li>
                <a
                  href="#testimonials"
                  onClick={(e) => {
                    e.preventDefault();
                    scrollToSection('#testimonials');
                  }}
                  className="hover:text-[#14532D] transition-colors"
                >
                  Testimonials
                </a>
              </li>
              <li>
                <a
                  href="#contact"
                  onClick={(e) => {
                    e.preventDefault();
                    scrollToSection('#contact');
                  }}
                  className="hover:text-[#14532D] transition-colors"
                >
                  Book a Clean
                </a>
              </li>
            </ul>
          </div>

          {/* Services Quick Select */}
          <div className="md:col-span-2">
            <h3 className="font-display text-sm font-semibold text-neutral-900 mb-3">Services</h3>
            <ul className="space-y-2.5 text-sm text-neutral-600">
              <li>
                <button
                  type="button"
                  onClick={() => onSelectService('residential')}
                  className="hover:text-[#14532D] transition-colors text-left cursor-pointer"
                >
                  Residential Cleaning
                </button>
              </li>
              <li>
                <button
                  type="button"
                  onClick={() => onSelectService('office')}
                  className="hover:text-[#14532D] transition-colors text-left cursor-pointer"
                >
                  Office Cleaning
                </button>
              </li>
              <li>
                <button
                  type="button"
                  onClick={() => onSelectService('deep')}
                  className="hover:text-[#14532D] transition-colors text-left cursor-pointer"
                >
                  Deep Cleaning
                </button>
              </li>
            </ul>
          </div>

          {/* Demo Contact */}
          <div className="md:col-span-3">
            <h3 className="font-display text-sm font-semibold text-neutral-900 mb-3">
              Demo Contact
            </h3>
            <ul className="space-y-2 text-sm text-neutral-600">
              <li className="tabular-nums">{DEMO_CONTACT.phone} (Demo)</li>
              <li>{DEMO_CONTACT.email}</li>
              <li>{DEMO_CONTACT.address}</li>
              <li className="text-xs text-neutral-500">{DEMO_CONTACT.hours}</li>
            </ul>
          </div>
        </div>

        <div className="pt-8 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 text-xs text-neutral-500">
          <p>© {new Date().getFullYear()} SparkClean (Fictional Demo Brand). All rights reserved.</p>
          <button
            type="button"
            onClick={() => scrollToSection('#top')}
            className="inline-flex items-center gap-1.5 text-neutral-600 hover:text-[#14532D] transition-colors cursor-pointer whitespace-nowrap"
          >
            <span>Back to top</span>
            <ArrowUp className="w-3.5 h-3.5" aria-hidden="true" />
          </button>
        </div>
      </div>
    </footer>
  );
}
