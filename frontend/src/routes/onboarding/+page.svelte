<script lang="ts">
	import { goto } from "$app/navigation";
	import { onMount } from "svelte";

	let { data } = $props();

	onMount(() => {
		const nextStep = Math.min((data.onboardingStep || 0) + 1, 4);
		goto(`/onboarding/step-${nextStep}`, { replaceState: true });
	});
</script>

<div class="flex items-center justify-center py-12">
	<p class="text-muted-foreground">Chargement...</p>
</div>
