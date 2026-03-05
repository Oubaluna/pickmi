import { redirect } from "@sveltejs/kit";
import { INTERNAL_API_URL } from "$env/static/private";
import type { LayoutServerLoad } from "./$types";

export const load: LayoutServerLoad = async ({ locals }) => {
	const { session, user } = await locals.safeGetSession();

	if (!session) {
		throw redirect(303, "/auth/login");
	}

	// Sync user to backend
	let onboardingData = { onboarding_step: 0, onboarding_completed: false };
	try {
		const response = await fetch(`${INTERNAL_API_URL}/auth/sync`, {
			method: "POST",
			headers: {
				"Content-Type": "application/json",
				Authorization: `Bearer ${session.access_token}`,
			},
		});
		if (response.ok) {
			onboardingData = await response.json();
		}
	} catch {
		// Continue with defaults
	}

	// If already onboarded, redirect to dashboard
	if (onboardingData.onboarding_completed) {
		throw redirect(303, "/dashboard");
	}

	return {
		session,
		user,
		onboardingStep: onboardingData.onboarding_step,
	};
};
