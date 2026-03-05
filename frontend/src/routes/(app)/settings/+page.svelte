<script lang="ts">
	import * as Card from "$lib/components/ui/card";
	import { Button } from "$lib/components/ui/button";
	import { Input } from "$lib/components/ui/input";
	import { Label } from "$lib/components/ui/label";
	import { toast } from "svelte-sonner";
	import { apiGet, apiPut } from "$lib/api/client";
	import type { Salon } from "$lib/types";
	import { onMount } from "svelte";

	let { data } = $props();

	let salon = $state<Salon | null>(null);
	let loading = $state(false);
	let saving = $state(false);

	let name = $state("");
	let address = $state("");
	let city = $state("");
	let postalCode = $state("");
	let phone = $state("");
	let email = $state("");

	onMount(async () => {
		loading = true;
		try {
			salon = await apiGet<Salon>("/salon/me", data.session?.access_token);
			if (salon) {
				name = salon.name;
				address = salon.address || "";
				city = salon.city || "";
				postalCode = salon.postal_code || "";
				phone = salon.phone || "";
				email = salon.email || "";
			}
		} catch {
			toast.error("Erreur lors du chargement des informations");
		}
		loading = false;
	});

	async function handleSave() {
		saving = true;
		try {
			await apiPut(
				"/salon/me",
				{ name, address, city, postal_code: postalCode, phone, email },
				data.session?.access_token,
			);
			toast.success("Informations mises à jour");
		} catch {
			toast.error("Erreur lors de la sauvegarde");
		}
		saving = false;
	}
</script>

<div class="space-y-6">
	<div>
		<h1 class="text-2xl font-bold tracking-tight">Mon salon</h1>
		<p class="text-muted-foreground">Gérez les informations de votre salon</p>
	</div>

	{#if loading}
		<Card.Root>
			<Card.Content class="py-8 text-center">
				<p class="text-muted-foreground">Chargement...</p>
			</Card.Content>
		</Card.Root>
	{:else}
		<Card.Root>
			<Card.Header>
				<Card.Title>Informations générales</Card.Title>
			</Card.Header>
			<Card.Content>
				<form onsubmit={(e) => { e.preventDefault(); handleSave(); }} class="space-y-4">
					<div class="grid gap-4 sm:grid-cols-2">
						<div class="space-y-2">
							<Label for="name">Nom du salon</Label>
							<Input id="name" bind:value={name} placeholder="Mon salon" />
						</div>
						<div class="space-y-2">
							<Label for="phone">Téléphone</Label>
							<Input id="phone" bind:value={phone} placeholder="01 23 45 67 89" />
						</div>
						<div class="space-y-2 sm:col-span-2">
							<Label for="address">Adresse</Label>
							<Input id="address" bind:value={address} placeholder="12 rue de la Paix" />
						</div>
						<div class="space-y-2">
							<Label for="city">Ville</Label>
							<Input id="city" bind:value={city} placeholder="Paris" />
						</div>
						<div class="space-y-2">
							<Label for="postalCode">Code postal</Label>
							<Input id="postalCode" bind:value={postalCode} placeholder="75001" maxlength={5} />
						</div>
						<div class="space-y-2">
							<Label for="email">Email</Label>
							<Input id="email" type="email" bind:value={email} placeholder="contact@monsalon.fr" />
						</div>
					</div>
					<div class="flex justify-end">
						<Button type="submit" disabled={saving}>
							{saving ? "Enregistrement..." : "Enregistrer"}
						</Button>
					</div>
				</form>
			</Card.Content>
		</Card.Root>
	{/if}
</div>
