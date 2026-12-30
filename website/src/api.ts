import { siteConfig } from './siteConfig';

export type BusinessTypeOption = {
  id: number;
  name: string;
  description?: string;
};

type ApiEnvelope<T> = {
  success: boolean;
  message?: string;
  data: T;
};

async function readJson<T>(response: Response): Promise<ApiEnvelope<T>> {
  const body = await response.json().catch(() => null) as ApiEnvelope<T> | null;
  if (!response.ok || !body || body.success === false) {
    throw new Error(body?.message || 'Clapp could not complete the request. Please try again.');
  }
  return body;
}

export async function loadBusinessTypes(): Promise<BusinessTypeOption[]> {
  const response = await fetch(`${siteConfig.apiUrl}/api/public/business-types`);
  const body = await readJson<BusinessTypeOption[]>(response);
  return body.data ?? [];
}

export type SignupPayload = {
  businessName: string;
  description?: string;
  businessType?: string;
  contact?: string;
  address?: string;
  ownerName: string;
  ownerEmail: string;
  ownerPhone: string;
  ownerPassword: string;
};

export async function createBusinessAccount(payload: SignupPayload) {
  const response = await fetch(`${siteConfig.apiUrl}/api/public/business-signup`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  const body = await readJson<{ businessId: number; businessName: string; ownerEmail: string; loginUrl: string }>(response);
  return body.data;
}
