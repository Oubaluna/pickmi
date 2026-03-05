<script lang="ts">
	import * as Card from "$lib/components/ui/card";
	import { Button } from "$lib/components/ui/button";
	import { Input } from "$lib/components/ui/input";
	import { Label } from "$lib/components/ui/label";
	import { Badge } from "$lib/components/ui/badge";
	import * as Dialog from "$lib/components/ui/dialog";
	import { toast } from "svelte-sonner";
	import { apiGet, apiPost, apiPut, apiDelete } from "$lib/api/client";
	import type { Stylist } from "$lib/types";
	import { onMount } from "svelte";
	import { Plus, Pencil, Trash2 } from "lucide-svelte";

	let { data } = $props();

	let stylists = $state<Stylist[]>([]);
	let loading = $state(true);
	let dialogOpen = $state(false);
	let editingId = $state<string | null>(null);

	let formName = $state("");
	let formColor = $state("#3B82F6");
	let formPhone = $state("");
	let formSpecialties = $state("");

	const COLORS = ["#3B82F6", "#EF4444", "#10B981", "#F59E0B", "#8B5CF6", "#EC4899", "#06B6D4", "#F97316"];

	onMount(loadStylists);

	async function loadStylists() {
		loading = true;
		try {
			stylists = await apiGet<Stylist[]>("/stylists/", data.session?.access_token);
		} catch {
			toast.error("Erreur lors du chargement");
		}
		loading = false;
	}

	function openAdd() {
		editingId = null;
		formName = "";
		formColor = COLORS[stylists.length % COLORS.length];
		formPhone = "";
		formSpecialties = "";
		dialogOpen = true;
	}

	function openEdit(s: Stylist) {
		editingId = s.id;
		formName = s.name;
		formColor = s.color;
		formPhone = s.phone || "";
		formSpecialties = s.specialties || "";
		dialogOpen = true;
	}

	async function handleSave() {
		if (!formName.trim()) {
			toast.error("Le prénom est obligatoire");
			return;
		}
		const body = {
			name: formName,
			color: formColor,
			phone: formPhone || null,
			specialties: formSpecialties || null,
		};

		try {
			if (editingId) {
				await apiPut(`/stylists/${editingId}`, body, data.session?.access_token);
				toast.success("Coiffeur modifié");
			} else {
				await apiPost("/stylists/", body, data.session?.access_token);
				toast.success("Coiffeur ajouté");
			}
			dialogOpen = false;
			await loadStylists();
		} catch {
			toast.error("Erreur lors de la sauvegarde");
		}
	}

	async function handleDelete(id: string) {
		try {
			await apiDelete(`/stylists/${id}`, data.session?.access_token);
			toast.success("Coiffeur supprimé");
			await loadStylists();
		} catch {
			toast.error("Erreur lors de la suppression");
		}
	}
</script>

<div class="space-y-6">
	<div class="flex items-center justify-between">
		<div>
			<h1 class="text-2xl font-bold tracking-tight">Mon équipe</h1>
			<p class="text-muted-foreground">Gérez vos coiffeurs et leurs spécialités</p>
		</div>
		<Button onclick={openAdd}>
			<Plus class="mr-2 h-4 w-4" />
			Ajouter un coiffeur
		</Button>
	</div>

	{#if loading}
		<p class="text-muted-foreground">Chargement...</p>
	{:else if stylists.length === 0}
		<Card.Root>
			<Card.Content class="flex flex-col items-center justify-center py-12">
				<h3 class="text-lg font-semibold">Aucun coiffeur</h3>
				<p class="text-muted-foreground mt-1 text-sm">
					Ajoutez votre premier coiffeur pour commencer.
				</p>
				<Button class="mt-4" onclick={openAdd}>Ajouter un coiffeur</Button>
			</Card.Content>
		</Card.Root>
	{:else}
		<div class="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
			{#each stylists as stylist}
				<Card.Root>
					<Card.Header class="flex flex-row items-center gap-3">
						<div class="h-4 w-4 rounded-full" style="background-color: {stylist.color}"></div>
						<Card.Title class="text-base">{stylist.name}</Card.Title>
						<div class="ml-auto flex gap-1">
							<Button variant="ghost" size="icon" onclick={() => openEdit(stylist)}>
								<Pencil class="h-3.5 w-3.5" />
							</Button>
							<Button variant="ghost" size="icon" onclick={() => handleDelete(stylist.id)}>
								<Trash2 class="h-3.5 w-3.5" />
							</Button>
						</div>
					</Card.Header>
					{#if stylist.specialties}
						<Card.Content>
							<div class="flex flex-wrap gap-1">
								{#each stylist.specialties.split(",") as spec}
									<Badge variant="secondary">{spec.trim()}</Badge>
								{/each}
							</div>
						</Card.Content>
					{/if}
				</Card.Root>
			{/each}
		</div>
	{/if}
</div>

<Dialog.Root bind:open={dialogOpen}>
	<Dialog.Content>
		<Dialog.Header>
			<Dialog.Title>{editingId ? "Modifier le coiffeur" : "Ajouter un coiffeur"}</Dialog.Title>
		</Dialog.Header>
		<div class="space-y-4 py-4">
			<div class="space-y-2">
				<Label for="stylistName">Prénom</Label>
				<Input id="stylistName" bind:value={formName} placeholder="Marie" />
			</div>
			<div class="space-y-2">
				<Label>Couleur calendrier</Label>
				<div class="flex gap-2">
					{#each COLORS as color}
						<button
							type="button"
							class="h-8 w-8 rounded-full ring-2 transition-all {formColor === color
								? 'ring-foreground ring-offset-2'
								: 'ring-transparent'}"
							style="background-color: {color}"
							onclick={() => (formColor = color)}
						></button>
					{/each}
				</div>
			</div>
			<div class="space-y-2">
				<Label for="stylistPhone">Téléphone (optionnel)</Label>
				<Input id="stylistPhone" bind:value={formPhone} placeholder="06 12 34 56 78" />
			</div>
			<div class="space-y-2">
				<Label for="stylistSpecialties">Spécialités (optionnel)</Label>
				<Input
					id="stylistSpecialties"
					bind:value={formSpecialties}
					placeholder="Coloration, Balayage"
				/>
			</div>
		</div>
		<Dialog.Footer>
			<Button variant="outline" onclick={() => (dialogOpen = false)}>Annuler</Button>
			<Button onclick={handleSave}>{editingId ? "Modifier" : "Ajouter"}</Button>
		</Dialog.Footer>
	</Dialog.Content>
</Dialog.Root>
