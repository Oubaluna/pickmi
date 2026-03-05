<script lang="ts">
	import { goto } from "$app/navigation";
	import { Button } from "$lib/components/ui/button";
	import * as Card from "$lib/components/ui/card";
	import { Input } from "$lib/components/ui/input";
	import { Label } from "$lib/components/ui/label";
	import { Switch } from "$lib/components/ui/switch";
	import { toast } from "svelte-sonner";
	import { apiPut } from "$lib/api/client";
	import { Clock } from "lucide-svelte";
	import type { HourItem } from "$lib/types";

	let { data } = $props();

	const DAYS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"];

	let hours = $state<HourItem[]>([
		{ day_of_week: 0, is_working: false, start_time: "09:00", end_time: "19:00", break_start: "12:00", break_end: "14:00" },
		{ day_of_week: 1, is_working: true, start_time: "09:00", end_time: "19:00", break_start: "12:00", break_end: "14:00" },
		{ day_of_week: 2, is_working: true, start_time: "09:00", end_time: "19:00", break_start: "12:00", break_end: "14:00" },
		{ day_of_week: 3, is_working: true, start_time: "09:00", end_time: "19:00", break_start: "12:00", break_end: "14:00" },
		{ day_of_week: 4, is_working: true, start_time: "09:00", end_time: "19:00", break_start: "12:00", break_end: "14:00" },
		{ day_of_week: 5, is_working: true, start_time: "09:00", end_time: "19:00", break_start: "12:00", break_end: "14:00" },
		{ day_of_week: 6, is_working: false, start_time: "09:00", end_time: "19:00", break_start: "12:00", break_end: "14:00" },
	]);

	let saving = $state(false);

	async function handleNext() {
		saving = true;
		try {
			await apiPut(
				"/onboarding/step/2",
				{ hours },
				data.session?.access_token,
			);
			goto("/onboarding/step-3");
		} catch {
			toast.error("Erreur lors de la sauvegarde");
		}
		saving = false;
	}
</script>

<Card.Root>
	<Card.Header>
		<Card.Title class="flex items-center gap-2 text-xl">
			<Clock class="h-5 w-5" />
			Vos horaires d'ouverture
		</Card.Title>
		<Card.Description>
			Ces horaires s'appliquent à tous vos coiffeurs par défaut.
			Vous pourrez personnaliser par coiffeur plus tard.
		</Card.Description>
	</Card.Header>
	<Card.Content>
		<div class="space-y-3">
			{#each hours as hour, i}
				<div class="flex flex-col gap-2 rounded-lg border p-3 sm:flex-row sm:items-center sm:gap-4">
					<div class="flex w-24 items-center gap-2">
						<Switch bind:checked={hour.is_working} />
						<span class="text-sm font-medium {hour.is_working ? '' : 'text-muted-foreground'}">
							{DAYS[hour.day_of_week]}
						</span>
					</div>

					{#if hour.is_working}
						<div class="flex flex-1 flex-wrap items-center gap-2 text-sm">
							<Input
								type="time"
								bind:value={hour.start_time}
								class="w-28"
							/>
							<span class="text-muted-foreground">à</span>
							<Input
								type="time"
								bind:value={hour.end_time}
								class="w-28"
							/>
							<span class="text-muted-foreground ml-2">Pause :</span>
							<Input
								type="time"
								bind:value={hour.break_start}
								class="w-28"
							/>
							<span class="text-muted-foreground">à</span>
							<Input
								type="time"
								bind:value={hour.break_end}
								class="w-28"
							/>
						</div>
					{:else}
						<span class="text-muted-foreground text-sm">Fermé</span>
					{/if}
				</div>
			{/each}
		</div>

		<div class="flex justify-between pt-6">
			<Button variant="outline" onclick={() => goto("/onboarding/step-1")}>
				Retour
			</Button>
			<Button onclick={handleNext} disabled={saving}>
				{saving ? "Enregistrement..." : "Continuer"}
			</Button>
		</div>
	</Card.Content>
</Card.Root>
