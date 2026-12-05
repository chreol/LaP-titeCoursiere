import type { Metadata } from 'next';
import Link from 'next/link';

export const metadata: Metadata = {
  title: "Mentions | La P'Tite Coursière",
  description: "Mentions de La P'Tite Coursière, service à la personne de CHREOL EMPIRE SARL à Yaoundé.",
  alternates: { canonical: '/mentions' },
};

export default function MentionsPage() {
  return (
    <main className="legal-page">
      <p className="kicker">CHREOL EMPIRE SARL</p>
      <h1>Mentions</h1>
      <p>La P&apos;Tite Coursière est un service à la personne proposé à Yaoundé, au Cameroun, par CHREOL EMPIRE SARL.</p>
      <h2>Contact</h2>
      <p>WhatsApp et téléphone : <a href="tel:+237671290827">671 290 827</a>. Horaires : 7 jours sur 7, de 07h à 18h.</p>
      <h2>Services</h2>
      <p>Ménage, lessive, repassage, vaisselle, repas, courses, coiffure enfant, transport et assistance quotidienne. Les montants affichés sur le site sont des prix de départ. Le coût exact est confirmé par message, selon le volume, la durée, le quartier et le besoin.</p>
      <h2>Quartiers</h2>
      <p>Tam-Tam, Jouvence, Simbock, Mendong, Rond-Point Express, Acacia, Damas, Nsimeyong et Terre Rouge. Pour un quartier voisin, la disponibilité se vérifie par message.</p>
      <h2>Messages</h2>
      <p>Un message WhatsApp sert à répondre à la demande et à organiser l&apos;intervention. Il n&apos;est pas utilisé pour autre chose sur ce site.</p>
      <p><Link href="/">Retour à l&apos;accueil</Link></p>
    </main>
  );
}
