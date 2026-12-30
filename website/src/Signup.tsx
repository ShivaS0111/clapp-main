import { useEffect, useState, type FormEvent } from 'react';
import { createBusinessAccount, loadBusinessTypes, type BusinessTypeOption } from './api';
import { siteConfig } from './siteConfig';

const fields = [
  { name: 'businessName', label: 'Business name', autoComplete: 'organization' },
  { name: 'ownerName', label: 'Your name', autoComplete: 'name' },
  { name: 'ownerEmail', label: 'Email address', type: 'email', autoComplete: 'email' },
  { name: 'ownerPhone', label: 'Phone number', type: 'tel', autoComplete: 'tel' },
  { name: 'ownerPassword', label: 'Password', type: 'password', autoComplete: 'new-password' },
];

const filePreview = window.location.protocol === 'file:';

export function Signup() {
  const [types, setTypes] = useState<BusinessTypeOption[]>([]);
  const [typesUnavailable, setTypesUnavailable] = useState(false);
  const [error, setError] = useState('');
  const [created, setCreated] = useState<Awaited<ReturnType<typeof createBusinessAccount>>>();
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    if (filePreview) return;
    let active = true;
    loadBusinessTypes().then((options) => {
      if (active) setTypes(options);
    }).catch(() => {
      if (active) setTypesUnavailable(true);
    });
    return () => { active = false; };
  }, []);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (saving) return;
    const values = new FormData(event.currentTarget);
    const value = (name: string) => String(values.get(name) ?? '').trim();
    setSaving(true);
    setError('');
    try {
      setCreated(await createBusinessAccount({
        businessName: value('businessName'),
        businessType: value('businessType'),
        ownerName: value('ownerName'),
        ownerEmail: value('ownerEmail'),
        ownerPhone: value('ownerPhone'),
        ownerPassword: String(values.get('ownerPassword') ?? ''),
        address: value('address'),
        description: value('description'),
      }));
    } catch (failure) {
      setError(failure instanceof Error && !(failure instanceof TypeError)
        ? failure.message
        : 'Clapp is temporarily unreachable. Please try again.');
    } finally {
      setSaving(false);
    }
  }

  return (
    <section className="signup" id="create-account" aria-labelledby="signup-title">
      <div className="wrap signup-grid">
        <div>
          <p className="kicker on-dark">GET STARTED</p>
          <h2 id="signup-title">Make your next move with Clapp.</h2>
          <p>Set up your business and owner account. Then sign in to add your first location and start building your catalog.</p>
          <ol className="setup-steps"><li>Create your owner account</li><li>Add your first store</li><li>Set up your products or services</li></ol>
        </div>
        {created ? (
          <div className="signup-card success" role="status">
            <h3>{created.businessName} is ready.</h3>
            <p>Sign in with {created.ownerEmail} to set up your first store.</p>
            <a className="button primary" href={siteConfig.appUrl}>Open Clapp ↗</a>
          </div>
        ) : (
          <form className="signup-card" onSubmit={submit}>
            <h3>Create a business account</h3>
            <p>{filePreview ? 'Design preview. Open the served Clapp site to create an account.' : 'Fields marked optional can be filled in later.'}</p>
            <fieldset disabled={saving || filePreview}>
              {fields.map((field) => (
                <label key={field.name}>{field.label}
                  <input name={field.name} type={field.type ?? 'text'} autoComplete={field.autoComplete}
                    required minLength={field.type === 'password' ? 8 : undefined}
                    aria-describedby={field.type === 'password' ? 'password-hint' : undefined} />
                  {field.type === 'password' && <small id="password-hint">At least 8 characters</small>}
                </label>
              ))}
              <label>Business type <small>(optional)</small>
                <select name="businessType" aria-describedby={typesUnavailable ? 'types-hint' : undefined}>
                  <option value="">Choose later</option>
                  {types.map((type) => <option key={type.id} value={type.name}>{type.name}</option>)}
                </select>
                {typesUnavailable && <small id="types-hint">Business types are temporarily unavailable.</small>}
              </label>
              <details className="optional">
                <summary>Add address or description</summary>
                <label>Business address <small>(optional)</small><input name="address" autoComplete="street-address" /></label>
                <label>Description <small>(optional)</small><textarea name="description" rows={3} /></label>
              </details>
              {error && <p className="error" role="alert">{error}</p>}
              <button className="button primary submit" type="submit">{saving ? 'Creating your account…' : 'Create business account ↗'}</button>
            </fieldset>
          </form>
        )}
      </div>
    </section>
  );
}
