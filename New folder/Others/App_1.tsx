import { useState } from 'react';
import { ContactSection } from './components/ContactSection';
import { Footer } from './components/Footer';
import { Hero } from './components/Hero';
import { Navbar } from './components/Navbar';
import { ServicesSection } from './components/ServicesSection';
import { TestimonialsSection } from './components/TestimonialsSection';
import { WhyChooseUs } from './components/WhyChooseUs';
import type { ServiceId } from './data/sparkcleanData';

export default function App() {
  const [selectedService, setSelectedService] = useState<ServiceId>('residential');

  const scrollToSection = (selector: string) => {
    const target = document.querySelector(selector);
    if (target) {
      target.scrollIntoView({ behavior: 'smooth' });
    }
  };

  const handleBookService = (serviceId?: ServiceId) => {
    if (serviceId) {
      setSelectedService(serviceId);
    }
    scrollToSection('#contact');

    window.setTimeout(() => {
      const nameInput = document.getElementById('enquiry-name');
      if (nameInput instanceof HTMLInputElement) {
        nameInput.focus({ preventScroll: true });
      }
    }, 450);
  };

  return (
    <div className="min-h-screen flex flex-col bg-white text-neutral-900">
      <Navbar onBookClick={() => handleBookService()} />

      <main className="flex-1">
        <Hero
          onBookClick={() => handleBookService()}
          onExploreServices={() => scrollToSection('#services')}
        />

        <ServicesSection
          selectedService={selectedService}
          onSelectService={(serviceId) => handleBookService(serviceId)}
        />

        <WhyChooseUs onBookClick={() => handleBookService()} />

        <TestimonialsSection
          onSelectService={(serviceId) => handleBookService(serviceId)}
        />

        <ContactSection
          selectedService={selectedService}
          onServiceChange={setSelectedService}
        />
      </main>

      <Footer onSelectService={(serviceId) => handleBookService(serviceId)} />
    </div>
  );
}
