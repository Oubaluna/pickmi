<script lang="ts">
	import { goto } from "$app/navigation";
	import { Button } from "$lib/components/ui/button";
	import * as Card from "$lib/components/ui/card";
	import { toast } from "svelte-sonner";
	import { apiPut, apiGet } from "$lib/api/client";
	import { Bot, CheckCircle, Sparkles } from "lucide-svelte";
	import type { Salon } from "$lib/types";
	import { onMount } from "svelte";

	let { data } = $props();

	const AI_NAMES = ["Sophie", "Julie", "Marie", "Claire", "Emma", "Léa"];

	let aiName = $state("Sophie");
	let greetingStyle = $state("formal");
	let saving = $state(false);
	let salonName = $state("votre salon");

	onMount(async () => {
		try {
			const salon = await apiGet<Salon>("/salon/me", data.session?.access_token);
			if (salon) {
				salonName = salon.name;
			}
		} catch {
			// Use default
		}
	});

	let previewMessage = $derived(
		greetingStyle === "formal"
			? `Salon ${salonName}, bonjour ! C'est ${aiName}, comment puis-je vous aider ?`
			: `Salon ${salonName}, salut ! C'est ${aiName}, qu'est-ce que je peux faire pour toi ?`,
	);

	async function handleFinish() {
		saving = true;
		try {
			await apiPut(
				"/onboarding/step/4",
				{ ai_name: aiName, greeting_style: greetingStyle },
				data.session?.access_token,
			);
			toast.success("Configuration terminée !");
			goto("/dashboard");
		} catch {
			toast.error("Erreur lors de la finalisation");
		}
		saving = false;
	}
</script>

<div class="space-y-6">
	<Card.Root>
		<Card.Header>
			<Card.Title class="flex items-center gap-2 text-xl">
				<Bot class="h-5 w-5" />
				Votre assistante IA
			</Card.Title>
			<Card.Description>
				Personnalisez votre réceptionniste virtuelle. C'est elle qui répondra à vos appels !
			</Card.Description>
		</Card.Header>
		<Card.Content class="space-y-6">
			<!-- AI Name -->
			<div class="space-y-2">
				<label class="text-sm font-medium">Choisissez un prénom pour votre assistante</label>
				<div class="flex flex-wrap gap-2">
					{#each AI_NAMES as name}
						<Button
							variant={aiName === name ? "default" : "outline"}
							size="sm"
							onclick={() => (aiName = name)}
						>
							{name}
						</Button>
					{/each}
				</div>
			</div>

			<!-- Greeting style -->
			<div class="space-y-2">
				<label class="text-sm font-medium">Style de communication</label>
				<div class="grid grid-cols-2 gap-3">
					<button
						type="button"
						class="rounded-lg border-2 p-4 text-left transition-colors {greetingStyle === 'formal'
							? 'border-primary bg-primary/5'
							: 'border-transparent bg-muted/50 hover:bg-muted'}"
						onclick={() => (greetingStyle = "formal")}
					>
						<p class="font-medium">Vouvoiement</p>
						<p class="text-muted-foreground mt-1 text-sm">
							Professionnel et respectueux. Recommandé pour la plupart des salons.
						</p>
					</button>
					<button
						type="button"
						class="rounded-lg border-2 p-4 text-left transition-colors {greetingStyle === 'casual'
							? 'border-primary bg-primary/5'
							: 'border-transparent bg-muted/50 hover:bg-muted'}"
						onclick={() => (greetingStyle = "casual")}
					>
						<p class="font-medium">Tutoiement</p>
						<p class="text-muted-foreground mt-1 text-sm">
							Chaleureux et décontracté. Idéal pour une ambiance conviviale.
						</p>
					</button>
				</div>
			</div>

			<!-- Preview -->
			<div class="bg-muted/50 rounded-xl p-6">
				<div class="mb-3 flex items-center gap-2">
					<Sparkles class="text-primary h-5 w-5" />
					<span class="text-sm font-semibold">Aperçu de l'accueil téléphonique</span>
				</div>
				<div class="bg-background rounded-lg p-4 shadow-sm">
					<p class="text-foreground italic">
						« {previewMessage} »
					</p>
				</div>
				<p class="text-muted-foreground mt-2 text-xs">
					Voici comment {aiName} accueillera vos clients au téléphone.
				</p>
			</div>
		</Card.Content>
	</Card.Root>

	<div class="flex justify-between">
		<Button variant="outline" onclick={() => goto("/onboarding/step-3")}>
			Retour
		</Button>
		<Button onclick={handleFinish} disabled={saving} size="lg" class="gap-2">
			<CheckCircle class="h-5 w-5" />
			{saving ? "Activation en cours..." : "Activer ma réceptionniste"}
		</Button>
	</div>
</div>
