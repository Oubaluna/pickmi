<script lang="ts">
	import * as Card from "$lib/components/ui/card";
	import { Button } from "$lib/components/ui/button";
	import { Input } from "$lib/components/ui/input";
	import { Label } from "$lib/components/ui/label";
	import { Badge } from "$lib/components/ui/badge";
	import * as Dialog from "$lib/components/ui/dialog";
	import { toast } from "svelte-sonner";
	import { apiGet, apiPost, apiPut, apiDelete } from "$lib/api/client";
	import type { Service } from "$lib/types";
	import { onMount } from "svelte";
	import { Plus, Pencil, Trash2 } from "lucide-svelte";

	let { data } = $props();

	let services = $state<Service[]>([]);
	let loading = $state(true);
	let dialogOpen = $state(false);
	let editingId = $state<string | null>(null);

	let formName = $state("");
	let formCategory = $state("coupe");
	let formDuration = $state(30);
	let formProcessing = $state(0);
	let formPrice = $state(0);

	const CATEGORIES: Record<string, string> = {
		coupe: "Coupe",
		couleur: "Couleur",
		coiffage: "Coiffage",
		soin: "Soin",
		barbe: "Barbe",
	};

	onMount(loadServices);

	async function loadServices() {
		loading = true;
		try {
			services = await apiGet<Service[]>("/services/", data.session?.access_token);
		} catch {
			toast.error("Erreur lors du chargement");
		}
		loading = false;
	}

	function openAdd() {
		editingId = null;
		formName = "";
		formCategory = "coupe";
		formDuration = 30;
		formProcessing = 0;
		formPrice = 0;
		dialogOpen = true;
	}

	function openEdit(s: Service) {
		editingId = s.id;
		formName = s.name;
		formCategory = s.category;
		formDuration = s.duration_minutes;
		formProcessing = s.processing_minutes;
		formPrice = s.price;
		dialogOpen = true;
	}

	async function handleSave() {
		if (!formName.trim()) {
			toast.error("Le nom est obligatoire");
			return;
		}
		const body = {
			name: formName,
			category: formCategory,
			duration_minutes: formDuration,
			processing_minutes: formProcessing,
			price: formPrice,
		};

		try {
			if (editingId) {
				await apiPut(`/services/${editingId}`, body, data.session?.access_token);
				toast.success("Prestation modifiée");
			} else {
				await apiPost("/services/", body, data.session?.access_token);
				toast.success("Prestation ajoutée");
			}
			dialogOpen = false;
			await loadServices();
		} catch {
			toast.error("Erreur lors de la sauvegarde");
		}
	}

	async function handleDelete(id: string) {
		try {
			await apiDelete(`/services/${id}`, data.session?.access_token);
			toast.success("Prestation supprimée");
			await loadServices();
		} catch {
			toast.error("Erreur lors de la suppression");
		}
	}

	function formatPrice(price: number): string {
		return new Intl.NumberFormat("fr-FR", { style: "currency", currency: "EUR" }).format(price);
	}

	function formatDuration(minutes: number): string {
		if (minutes < 60) return `${minutes} min`;
		const h = Math.floor(minutes / 60);
		const m = minutes % 60;
		return m ? `${h}h${m.toString().padStart(2, "0")}` : `${h}h`;
	}
</script>

<div class="space-y-6">
	<div class="flex items-center justify-between">
		<div>
			<h1 class="text-2xl font-bold tracking-tight">Mes prestations</h1>
			<p class="text-muted-foreground">Gérez votre catalogue de services</p>
		</div>
		<Button onclick={openAdd}>
			<Plus class="mr-2 h-4 w-4" />
			Ajouter une prestation
		</Button>
	</div>

	{#if loading}
		<p class="text-muted-foreground">Chargement...</p>
	{:else if services.length === 0}
		<Card.Root>
			<Card.Content class="flex flex-col items-center justify-center py-12">
				<h3 class="text-lg font-semibold">Aucune prestation</h3>
				<p class="text-muted-foreground mt-1 text-sm">
					Ajoutez vos prestations pour que votre IA puisse proposer des rendez-vous.
				</p>
				<Button class="mt-4" onclick={openAdd}>Ajouter une prestation</Button>
			</Card.Content>
		</Card.Root>
	{:else}
		<div class="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
			{#each services as service}
				<Card.Root>
					<Card.Header class="flex flex-row items-center justify-between">
						<div>
							<Card.Title class="text-base">{service.name}</Card.Title>
							<Badge variant="secondary" class="mt-1">
								{CATEGORIES[service.category] || service.category}
							</Badge>
						</div>
						<div class="flex gap-1">
							<Button variant="ghost" size="icon" onclick={() => openEdit(service)}>
								<Pencil class="h-3.5 w-3.5" />
							</Button>
							<Button variant="ghost" size="icon" onclick={() => handleDelete(service.id)}>
								<Trash2 class="h-3.5 w-3.5" />
							</Button>
						</div>
					</Card.Header>
					<Card.Content>
						<div class="flex items-center justify-between text-sm">
							<span class="text-muted-foreground">
								{formatDuration(service.duration_minutes + service.processing_minutes)}
							</span>
							<span class="font-semibold">{formatPrice(service.price)}</span>
						</div>
					</Card.Content>
				</Card.Root>
			{/each}
		</div>
	{/if}
</div>

<Dialog.Root bind:open={dialogOpen}>
	<Dialog.Content>
		<Dialog.Header>
			<Dialog.Title>{editingId ? "Modifier la prestation" : "Ajouter une prestation"}</Dialog.Title>
		</Dialog.Header>
		<div class="space-y-4 py-4">
			<div class="space-y-2">
				<Label for="svcName">Nom</Label>
				<Input id="svcName" bind:value={formName} placeholder="Coupe femme" />
			</div>
			<div class="space-y-2">
				<Label for="svcCategory">Catégorie</Label>
				<select id="svcCategory" bind:value={formCategory}
					class="border-input bg-background ring-offset-background flex h-10 w-full rounded-md border px-3 py-2 text-sm">
					{#each Object.entries(CATEGORIES) as [value, label]}
						<option {value}>{label}</option>
					{/each}
				</select>
			</div>
			<div class="grid grid-cols-2 gap-4">
				<div class="space-y-2">
					<Label for="svcDuration">Durée (min)</Label>
					<Input id="svcDuration" type="number" bind:value={formDuration} min={5} step={5} />
				</div>
				<div class="space-y-2">
					<Label for="svcProcessing">Temps de pose (min)</Label>
					<Input id="svcProcessing" type="number" bind:value={formProcessing} min={0} step={5} />
				</div>
			</div>
			<div class="space-y-2">
				<Label for="svcPrice">Prix (€)</Label>
				<Input id="svcPrice" type="number" bind:value={formPrice} min={0} step={0.5} />
			</div>
		</div>
		<Dialog.Footer>
			<Button variant="outline" onclick={() => (dialogOpen = false)}>Annuler</Button>
			<Button onclick={handleSave}>{editingId ? "Modifier" : "Ajouter"}</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
