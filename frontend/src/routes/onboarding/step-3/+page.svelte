<script lang="ts">
	import { goto } from "$app/navigation";
	import { Button } from "$lib/components/ui/button";
	import * as Card from "$lib/components/ui/card";
	import { Input } from "$lib/components/ui/input";
	import { Label } from "$lib/components/ui/label";
	import * as Tabs from "$lib/components/ui/tabs";
	import { Badge } from "$lib/components/ui/badge";
	import { toast } from "svelte-sonner";
	import { apiPut } from "$lib/api/client";
	import { Users, Scissors, Plus, Trash2, Sparkles } from "lucide-svelte";

	let { data } = $props();

	const COLORS = ["#3B82F6", "#EF4444", "#10B981", "#F59E0B", "#8B5CF6", "#EC4899"];
	const CATEGORIES: Record<string, string> = {
		coupe: "Coupe",
		couleur: "Couleur",
		coiffage: "Coiffage",
		soin: "Soin",
		barbe: "Barbe",
	};

	interface StylistForm {
		name: string;
		color: string;
		phone: string;
		specialties: string;
	}

	interface ServiceForm {
		name: string;
		category: string;
		duration_minutes: number;
		processing_minutes: number;
		price: number;
		price_max: number | null;
	}

	let stylists = $state<StylistForm[]>([
		{ name: "", color: COLORS[0], phone: "", specialties: "" },
	]);

	let services = $state<ServiceForm[]>([]);
	let saving = $state(false);

	function addStylist() {
		stylists = [
			...stylists,
			{ name: "", color: COLORS[stylists.length % COLORS.length], phone: "", specialties: "" },
		];
	}

	function removeStylist(index: number) {
		stylists = stylists.filter((_, i) => i !== index);
	}

	function loadDefaultCatalog() {
		services = [
			{ name: "Coupe femme", category: "coupe", duration_minutes: 45, processing_minutes: 0, price: 35, price_max: null },
			{ name: "Coupe homme", category: "coupe", duration_minutes: 30, processing_minutes: 0, price: 22, price_max: null },
			{ name: "Coupe enfant", category: "coupe", duration_minutes: 20, processing_minutes: 0, price: 15, price_max: null },
			{ name: "Brushing", category: "coiffage", duration_minutes: 30, processing_minutes: 0, price: 25, price_max: null },
			{ name: "Coloration", category: "couleur", duration_minutes: 60, processing_minutes: 30, price: 55, price_max: null },
			{ name: "Mèches / Balayage", category: "couleur", duration_minutes: 120, processing_minutes: 0, price: 75, price_max: null },
			{ name: "Soin", category: "soin", duration_minutes: 20, processing_minutes: 0, price: 20, price_max: null },
			{ name: "Barbe", category: "barbe", duration_minutes: 15, processing_minutes: 0, price: 12, price_max: null },
		];
		toast.success("Catalogue standard chargé !");
	}

	function addService() {
		services = [
			...services,
			{ name: "", category: "coupe", duration_minutes: 30, processing_minutes: 0, price: 0, price_max: null },
		];
	}

	function removeService(index: number) {
		services = services.filter((_, i) => i !== index);
	}

	async function handleNext() {
		const validStylists = stylists.filter((s) => s.name.trim());
		if (validStylists.length === 0) {
			toast.error("Ajoutez au moins un coiffeur");
			return;
		}
		if (services.length === 0) {
			toast.error("Ajoutez au moins une prestation");
			return;
		}

		saving = true;
		try {
			await apiPut(
				"/onboarding/step/3",
				{
					stylists: validStylists.map((s) => ({
						name: s.name,
						color: s.color,
						phone: s.phone || null,
						specialties: s.specialties || null,
					})),
					services: services.map((s) => ({
						name: s.name,
						category: s.category,
						duration_minutes: s.duration_minutes,
						processing_minutes: s.processing_minutes,
						price: s.price,
						price_max: s.price_max,
					})),
				},
				data.session?.access_token,
			);
			goto("/onboarding/step-4");
		} catch {
			toast.error("Erreur lors de la sauvegarde");
		}
		saving = false;
	}
</script>

<div class="space-y-6">
	<Tabs.Root value="equipe">
		<Tabs.List class="grid w-full grid-cols-2">
			<Tabs.Trigger value="equipe" class="flex items-center gap-2">
				<Users class="h-4 w-4" />
				Équipe
			</Tabs.Trigger>
			<Tabs.Trigger value="prestations" class="flex items-center gap-2">
				<Scissors class="h-4 w-4" />
				Prestations
			</Tabs.Trigger>
		</Tabs.List>

		<Tabs.Content value="equipe">
			<Card.Root>
				<Card.Header>
					<Card.Title class="text-lg">Vos coiffeurs</Card.Title>
					<Card.Description>
						Ajoutez les membres de votre équipe. Le prénom suffit !
					</Card.Description>
				</Card.Header>
				<Card.Content class="space-y-4">
					{#each stylists as stylist, i}
						<div class="flex items-center gap-3 rounded-lg border p-3">
							<div class="flex gap-1">
								{#each COLORS as color}
									<button
										type="button"
										class="h-5 w-5 rounded-full transition-all {stylist.color === color
											? 'ring-2 ring-foreground ring-offset-1'
											: 'opacity-40 hover:opacity-100'}"
										style="background-color: {color}"
										onclick={() => (stylist.color = color)}
									></button>
								{/each}
							</div>
							<Input
								bind:value={stylist.name}
								placeholder={i === 0 ? "Votre prénom (ou « Moi »)" : "Prénom du coiffeur"}
								class="flex-1"
							/>
							{#if stylists.length > 1}
								<Button variant="ghost" size="icon" onclick={() => removeStylist(i)}>
									<Trash2 class="h-4 w-4" />
								</Button>
							{/if}
						</div>
					{/each}

					<Button variant="outline" onclick={addStylist} class="w-full">
						<Plus class="mr-2 h-4 w-4" />
						Ajouter un coiffeur
					</Button>
				</Card.Content>
			</Card.Root>
		</Tabs.Content>

		<Tabs.Content value="prestations">
			<Card.Root>
				<Card.Header>
					<div class="flex items-center justify-between">
						<div>
							<Card.Title class="text-lg">Vos prestations</Card.Title>
							<Card.Description>
								Définissez vos services avec leurs durées et prix.
							</Card.Description>
						</div>
						{#if services.length === 0}
							<Button variant="secondary" onclick={loadDefaultCatalog}>
								<Sparkles class="mr-2 h-4 w-4" />
								Charger le catalogue standard
							</Button>
						{/if}
					</div>
				</Card.Header>
				<Card.Content class="space-y-3">
					{#if services.length === 0}
						<div class="flex flex-col items-center py-8 text-center">
							<Scissors class="text-muted-foreground mb-3 h-10 w-10" />
							<p class="text-muted-foreground text-sm">
								Chargez le catalogue standard ou ajoutez vos prestations une par une.
							</p>
							<div class="mt-4 flex gap-2">
								<Button variant="secondary" onclick={loadDefaultCatalog}>
									<Sparkles class="mr-2 h-4 w-4" />
									Catalogue standard
								</Button>
								<Button variant="outline" onclick={addService}>
									<Plus class="mr-2 h-4 w-4" />
									Ajouter manuellement
								</Button>
							</div>
						</div>
					{:else}
						{#each services as service, i}
							<div class="rounded-lg border p-3">
								<div class="flex items-center gap-2">
									<Input
										bind:value={service.name}
										placeholder="Nom de la prestation"
										class="flex-1"
									/>
									<Badge variant="secondary">
										{CATEGORIES[service.category] || service.category}
									</Badge>
									<Button variant="ghost" size="icon" onclick={() => removeService(i)}>
										<Trash2 class="h-4 w-4" />
									</Button>
								</div>
								<div class="mt-2 flex flex-wrap items-center gap-2">
									<div class="flex items-center gap-1">
										<Input
											type="number"
											bind:value={service.duration_minutes}
											class="w-20"
											min={5}
											step={5}
										/>
										<span class="text-muted-foreground text-xs">min</span>
									</div>
									<div class="flex items-center gap-1">
										<Input
											type="number"
											bind:value={service.price}
											class="w-20"
											min={0}
											step={0.5}
										/>
										<span class="text-muted-foreground text-xs">€</span>
									</div>
									<select
										bind:value={service.category}
										class="border-input bg-background h-10 rounded-md border px-2 text-sm"
									>
										{#each Object.entries(CATEGORIES) as [value, label]}
											<option {value}>{label}</option>
										{/each}
									</select>
								</div>
							</div>
						{/each}

						<Button variant="outline" onclick={addService} class="w-full">
							<Plus class="mr-2 h-4 w-4" />
							Ajouter une prestation
						</Button>
					{/if}
				</Card.Content>
			</Card.Root>
		</Tabs.Content>
	</Tabs.Root>

	<div class="flex justify-between">
		<Button variant="outline" onclick={() => goto("/onboarding/step-2")}>
			Retour
		</Button>
		<Button onclick={handleNext} disabled={saving}>
			{saving ? "Enregistrement..." : "Continuer"}
		</Button>
	</div>
</div>
