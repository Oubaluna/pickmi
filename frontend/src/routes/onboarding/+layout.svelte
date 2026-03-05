<script lang="ts">
	import { page } from "$app/stores";
	import { Progress } from "$lib/components/ui/progress";

	let { data, children } = $props();

	const steps = [
		{ path: "/onboarding/step-1", label: "Votre salon" },
		{ path: "/onboarding/step-2", label: "Vos horaires" },
		{ path: "/onboarding/step-3", label: "Équipe & Prestations" },
		{ path: "/onboarding/step-4", label: "Votre assistante" },
	];

	let currentStep = $derived(
		Math.max(
			1,
			steps.findIndex((s) => $page.url.pathname.startsWith(s.path)) + 1,
		),
	);
</script>

<div class="min-h-screen bg-muted/30">
	<!-- Header with progress -->
	<div class="border-b bg-background">
		<div class="mx-auto max-w-3xl px-4 py-6">
			<div class="mb-1 flex items-center justify-between">
				<h1 class="text-lg font-semibold">Configuration de votre salon</h1>
				<span class="text-muted-foreground text-sm">Étape {currentStep} sur 4</span>
			</div>
			<Progress value={(currentStep / 4) * 100} class="h-2" />
			<div class="mt-3 flex justify-between">
				{#each steps as step, i}
					<span
						class="text-xs {i + 1 <= currentStep
							? 'text-primary font-medium'
							: 'text-muted-foreground'}"
					>
						{step.label}
					</span>
				{/each}
			</div>
		</div>
	</div>

	<!-- Content -->
	<div class="mx-auto max-w-3xl px-4 py-8">
		{@render children()}
	</div>
</div>
