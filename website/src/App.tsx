import { useState } from 'react';
import { Signup } from './Signup';
import { siteConfig } from './siteConfig';

const paths = {
  calendar: 'M7 3v4m10-4v4M4 10h16M6 5h12a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2Z',
  sales: 'M5 4h14v17l-3-2-4 2-4-2-3 2V4Zm4 5h6m-6 4h6',
  stock: 'm3 7 9-4 9 4v10l-9 4-9-4V7Zm0 0 9 4 9-4m-9 4v10m-5-16 9 4',
  stores: 'M4 20h16M6 20V9l6-5 6 5v11m-8 0v-6h4v6',
  grid: 'M4 4h6v6H4zm10 0h6v6h-6zM4 14h6v6H4zm10 0h6v6h-6z',
  check: 'm5 12 4 4L19 6',
  spark: 'M12 2c0 6 4 10 10 10-6 0-10 4-10 10 0-6-4-10-10-10 6 0 10-4 10-10Z',
  arrow: 'M4 12h15m-6-6 6 6-6 6',
};

type IconName = keyof typeof paths;

function Icon({ name }: { name: IconName }) {
  return <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.65" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={paths[name]} /></svg>;
}

const workflows = [
  { icon: 'calendar', name: 'Bookings', title: 'Give customers a smoother way to book.', copy: 'Let customers pick a service, time and available professional. Keep team schedules organized and make repeat visits easier.', metrics: [['Appointments', '24'], ['Confirmed', '18'], ['Professionals', '6']], activity: [['Haircut & styling', '10:00 AM'], ['Hydrating facial', '11:30 AM'], ['Hair spa', '1:00 PM']], activityTitle: 'Upcoming appointments' },
  { icon: 'sales', name: 'Point of sale', title: 'Take customers from counter to checkout.', copy: 'Sell products, services and packages in the same checkout. Record cash payments and issue invoices for completed sales.', metrics: [['Orders', '18'], ['Recorded sales', '₹12,480'], ['Invoices', '14']], activity: [['Hair care combo', '₹1,450'], ['Styling session', '₹850'], ['Daily care shampoo', '₹480']], activityTitle: 'Recent sales' },
  { icon: 'stock', name: 'Inventory', title: 'Know what is on the shelf.', copy: 'Track stock by location and lot, manage store-specific prices and see what is available before promising it to a customer.', metrics: [['Products', '42'], ['Units in stock', '286'], ['Stock lots', '19']], activity: [['Daily care shampoo', '24 units'], ['Hair repair mask', '8 units'], ['Hair serum', '2 units']], activityTitle: 'Products in stock' },
  { icon: 'stores', name: 'Multi-store', title: 'Run every location with one view.', copy: 'Keep each store’s catalog, staff and activity in its own workspace. Give your team access based on their role and location.', metrics: [['Locations', '2'], ['Team members', '12'], ['Catalog items', '42']], activity: [['Hitech City', 'Open'], ['Banjara Hills', 'Open'], ['Store team', '12 members']], activityTitle: 'Location overview' },
] as const;

function Brand() {
  return <a className="brand" href="#top" aria-label="Clapp home"><span className="brand-mark"><Icon name="spark" /></span>clapp<span className="brand-period">.</span></a>;
}

function ProductPreview({ selected, select }: { selected: number; select: (index: number) => void }) {
  const workflow = workflows[selected];
  return (
    <div className="product-preview">
      <div className="preview-bg" aria-hidden="true" />
      <div className="app-frame" aria-label="Clapp interactive preview with sample data">
        <aside className="app-side" aria-label="Preview workflows">
          <div className="app-brand"><span className="brand-mark"><Icon name="spark" /></span><b>clapp.</b></div>
          <div className="app-store"><span>B</span><div><b>Bloom Studio</b><small>Hitech City</small></div></div>
          <div className="app-links">
            {workflows.map((item, index) => <button key={item.name} type="button" aria-pressed={selected === index} onClick={() => select(index)}><Icon name={item.icon} /><span>{item.name}</span></button>)}
          </div>
        </aside>
        <div className="app-content" aria-live="polite">
          <div className="app-top"><span>Workspace / {workflow.name}</span><span className="demo-label">Sample data</span></div>
          <div className="app-body">
            <p className="app-date">BLOOM STUDIO</p>
            <h2>{selected === 0 ? 'Today’s schedule' : workflow.name}</h2>
            <div className="stats">{workflow.metrics.map(([label, amount]) => <div key={label}><span>{label}</span><strong>{amount}</strong></div>)}</div>
            <div className="activity">
              <h3>{workflow.activityTitle}</h3>
              {workflow.activity.map(([label, value], index) => <div className="activity-row" key={label}>
                <span className={'activity-icon shade-' + index}><Icon name={workflow.icon} /></span>
                <b>{label}</b><span>{value}</span>
              </div>)}
            </div>
          </div>
        </div>
      </div>
      <div className="preview-caption"><Icon name="check" /><span>Catalog, checkout and bookings in one workspace</span></div>
    </div>
  );
}

const audiences = [
  { icon: 'calendar', title: 'Salons & studios', copy: 'Let customers book a stylist or service at a time that works for them. Keep add-ons and packages in the same catalog.' },
  { icon: 'stock', title: 'Shops & boutiques', copy: 'See what is available before customers pay. Keep sales, stock and invoices connected from shelf to counter.' },
  { icon: 'stores', title: 'Multi-location teams', copy: 'Give customers a consistent experience across locations while each team manages its own offerings and schedule.' },
] as const;

export function App() {
  const [selected, setSelected] = useState(0);
  const [mobileNav, setMobileNav] = useState(false);

  return (
    <div id="top">
      <a href="#main" className="skip-link">Skip to content</a>
      <header className="site-header">
        <div className="wrap header-inner">
          <Brand />
          <button className="menu-button" type="button" aria-expanded={mobileNav} aria-controls="site-nav" onClick={() => setMobileNav(!mobileNav)}>Menu {mobileNav ? '−' : '+'}</button>
          <nav id="site-nav" aria-label="Main navigation" className={mobileNav ? 'nav is-open' : 'nav'} onClick={() => setMobileNav(false)}>
            <a href="#platform">Platform</a><a href="#benefits">Who it’s for</a><a href="#questions">FAQ</a>
          </nav>
          <div className="header-actions"><a className="signin" href={siteConfig.appUrl}>Sign in</a><a className="button primary" href="#create-account">Create account <Icon name="arrow" /></a></div>
        </div>
      </header>
      <main id="main">
        <section className="hero">
          <div className="wrap hero-grid">
            <div className="hero-copy">
              <p className="hero-tag"><Icon name="spark" /> For shops, studios & service businesses</p>
              <h1>Run your business.<br /><em>Delight your customers.</em></h1>
              <p className="intro">Turn discovery into a booking or a sale. Clapp connects your catalog, appointments, checkout and inventory so your team can give customers a smoother experience.</p>
              <div className="hero-actions"><a className="button primary" href="#create-account">Create a business account <Icon name="arrow" /></a><a className="button secondary" href="#platform">Explore the platform</a></div>
              <ul className="hero-checks"><li><Icon name="check" /> Products & services</li><li><Icon name="check" /> One store or many</li></ul>
            </div>
            <ProductPreview selected={selected} select={setSelected} />
          </div>
        </section>
        <section className="platform wrap" id="platform">
          <div className="section-heading"><p className="kicker">THE PLATFORM</p><h2>From first booking to next visit.</h2><p>Connect the work your team does every day with the experience your customers see.</p></div>
          <div className="features">
            {workflows.map((item) => <article className="feature-card" key={item.name}><div className="feature-icon"><Icon name={item.icon} /></div><p className="feature-name">{item.name}</p><h3>{item.title}</h3><p>{item.copy}</p></article>)}
          </div>
        </section>
        <section className="benefits" id="benefits">
          <div className="wrap benefits-inner">
            <div className="section-heading"><p className="kicker">WHO IT’S FOR</p><h2>Better days for your team.<br />Better visits for customers.</h2></div>
            <div className="audiences">{audiences.map((item) => <article key={item.title}><span className="feature-icon"><Icon name={item.icon} /></span><div><h3>{item.title}</h3><p>{item.copy}</p></div></article>)}</div>
          </div>
        </section>
        <section className="wrap faq" id="questions">
          <div className="section-heading"><p className="kicker">FAQ</p><h2>Before you get started.</h2></div>
          <div>
            <details><summary>Can I offer products and services together?</summary><p>Yes. A business can offer both, set them up by store and sell them through the same point of sale.</p></details>
            <details><summary>Can I start with one location?</summary><p>Yes. Create a business account, add your first store and add locations as you grow.</p></details>
            <details><summary>What happens after I create my account?</summary><p>Sign in with your owner email and password. From the workspace, add your first location and configure what customers can book or buy.</p></details>
          </div>
        </section>
        <Signup />
      </main>
      <footer className="wrap footer"><Brand /><p>Commerce and bookings for local businesses.</p><a href={siteConfig.appUrl}>Sign in ↗</a></footer>
    </div>
  );
}
