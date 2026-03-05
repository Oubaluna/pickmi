<script lang="ts">
	import * as Card from "$lib/components/ui/card";
	import { Button } from "$lib/components/ui/button";
	import { Input } from "$lib/components/ui/input";
	import { Label } from "$lib/components/ui/label";
	import { Switch } from "$lib/components/ui/switch";
	import { toast } from "svelte-sonner";
	import { apiGet, apiPut } from "$lib/api/client";
	import type { Salon } from "$lib/types";
	import { onMount } from "svelte";

	let { data } = $props();

	let salon = $state<Salon | null>(null);
	let loading = $state(true);
	let saving = $state(false);

	let aiName = $state("Sophie");
	let greetingStyle = $state("formal");
	let handoffEnabled = $state(true);
	let handoffPhone = $state("");

	const AI_NAMES = ["Sophie", "Julie", "Marie", "Claire", "Emma", "Léa"];

	onMount(async () => {
		try {
			salon = await apiGet<Salon>("/salon/me", data.session?.access_token);
			if (salon) {
				aiName = salon.ai_name;
				greetingStyle = salon.greeting_style;
				handoffEnabled = salon.handoff_enabled;
				handoffPhone = salon.handoff_phone || "";
			}
		} catch {
			toast.error("Erreur lors du chargement");
		}
		loading = false;
	});

	async function handleSave() {
		saving = true;
		try {
			await apiPut(
				"/salon/me",
				{
					ai_name: aiName,
					greeting_style: greetingStyle,
					handoff_enabled: handoffEnabled,
					handoff_phone: handoffPhone || null,
				},
				data.session?.access_token,
			);
			toast.success("Configuration IA mise à jour");
		} catch {
			toast.error("Erreur lors de la sauvegarde");
		}
		saving = false;
	}
</script>

<div class="space-y-6">
	<div>
		<h1 class="text-2xl font-bold tracking-tight">Mon assistante IA</h1>
		<p class="text-muted-foreground">Personnalisez votre réceptionniste virtuelle</p>
	</div>

	{#if loading}
		<p class="text-muted-foreground">Chargement...</p>
	{:else}
		<Card.Root>
			<Card.Header>
				<Card.Title>Personnalité</Card.Title>
			</Card.Header>
			<Card.Content class="space-y-6">
				<div class="space-y-2">
					<Label>Prénom de l'IA</Label>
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

				<div class="space-y-2">
					<Label>Style de communication</Label>
					<div class="flex gap-2">
						<Button
							variant={greetingStyle === "formal" ? "default" : "outline"}
							size="sm"
							onclick={() => (greetingStyle = "formal")}
						>
							Vouvoiement
						</Button>
						<Button
							variant={greetingStyle === "casual" ? "default" : "outline"}
							size="sm"
							onclick={() => (greetingStyle = "casual")}
						>
							Tutoiement
						</Button>
					</div>
				</div>
			</Card.Content>
		</Card.Root>

		<Card.Root>
			<Card.Header>
				<Card.Title>Transfert humain</Card.Title>
				<Card.Description>
					Configurez le transfert vers un humain quand l'IA ne peut pas répondre
				</Card.Description>
			</Card.Header>
			<Card.Content class="space-y-4">
				<div class="flex items-center justify-between">
					<Label for="handoff">Activer le transfert humain</Label>
					<Switch id="handoff" bind:checked={handoffEnabled} />
				</div>
				{#if handoffEnabled}
					<div class="space-y-2">
						<Label for="handoffPhone">Numéro de transfert</Label>
						<Input
							id="handoffPhone"
							bind:value={handoffPhone}
							placeholder="01 23 45 67 89"
						/>
						<p class="text-muted-foreground text-xs">
							Numéro vers lequel l'appel sera transféré si nécessaire
						</p>
					</div>
				{/if}
			</Card.Content>
		</Card.Root>

		<div class="flex justify-end">
			<Button onclick={handleSave} disabled={saving}>
				{saving ? "Enregistrement..." : "Enregistrer"}
			</Button>
		</div>
	{/if}
</div>
