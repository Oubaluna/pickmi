import { redirect } from "@sveltejs/kit";
import { INTERNAL_API_URL } from "$env/static/private";
import type { LayoutServerLoad } from "./$types";

export const load: LayoutServerLoad = async ({ locals }) => {
	const { session, user } = await locals.safeGetSession();

	if (!session) {
		throw redirect(303, "/auth/login");
	}

	// Sync user and check onboarding
	try {
		const response = await fetch(`${INTERNAL_API_URL}/auth/sync`, {
			method: "POST",
			headers: {
				"Content-Type": "application/json",
				Authorization: `Bearer ${session.access_token}`,
			},
		});

		if (response.ok) {
			const data = await response.json();
			if (!data.onboarding_completed) {
				const nextStep = Math.min((data.onboarding_step || 0) + 1, 4);
				throw redirect(303, `/onboarding/step-${nextStep}`);
			}
		}
	} catch (e) {
		if (e && typeof e === "object" && "status" in e && (e as any).status === 303) {
			throw e;
		}
	}

	return { session, user };
};
