import { PUBLIC_API_URL } from "$env/static/public";

class ApiError extends Error {
	status: number;
	constructor(status: number, message: string) {
		super(message);
		this.status = status;
	}
}

export async function apiRequest<T>(
	path: string,
	options: RequestInit = {},
	accessToken?: string,
): Promise<T> {
	const headers: Record<string, string> = {
		"Content-Type": "application/json",
		...(options.headers as Record<string, string>),
	};

	if (accessToken) {
		headers["Authorization"] = `Bearer ${accessToken}`;
	}

	const response = await fetch(`${PUBLIC_API_URL}${path}`, {
		...options,
		headers,
	});

	if (!response.ok) {
		const text = await response.text();
		throw new ApiError(response.status, text);
	}

	if (response.status === 204) {
		return undefined as T;
	}

	return response.json();
}

export function apiGet<T>(path: string, accessToken?: string) {
	return apiRequest<T>(path, {}, accessToken);
}

export function apiPost<T>(path: string, body: unknown, accessToken?: string) {
	return apiRequest<T>(path, { method: "POST", body: JSON.stringify(body) }, accessToken);
}

export function apiPut<T>(path: string, body: unknown, accessToken?: string) {
	return apiRequest<T>(path, { method: "PUT", body: JSON.stringify(body) }, accessToken);
}

export function apiDelete<T>(path: string, accessToken?: string) {
	return apiRequest<T>(path, { method: "DELETE" }, accessToken);
}
