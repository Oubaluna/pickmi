<script lang="ts">
	import { goto } from "$app/navigation";
	import { Button } from "$lib/components/ui/button";
	import * as Card from "$lib/components/ui/card";
	import { Input } from "$lib/components/ui/input";
	import { Label } from "$lib/components/ui/label";
	import { toast } from "svelte-sonner";
	import { apiPut } from "$lib/api/client";
	import { MapPin, Shield } from "lucide-svelte";

	let { data } = $props();

	let name = $state("");
	let address = $state("");
	let city = $state("");
	let postalCode = $state("");
	let phone = $state("");
	let email = $state("");
	let saving = $state(false);

	async function handleNext() {
		if (!name.trim()) {
			toast.error("Le nom du salon est obligatoire");
			return;
		}

		saving = true;
		try {
			await apiPut(
				"/onboarding/step/1",
				{ name, address, city, postal_code: postalCode, phone, email },
				data.session?.access_token,
			);
			goto("/onboarding/step-2");
		} catch (e) {
			toast.error("Erreur lors de la sauvegarde");
		}
		saving = false;
	}
</script>

<Card.Root>
	<Card.Header>
		<Card.Title class="flex items-center gap-2 text-xl">
			<MapPin class="h-5 w-5" />
			Votre salon
		</Card.Title>
		<Card.Description>
			Commençons par les informations de base de votre salon de coiffure.
		</Card.Description>
	</Card.Header>
	<Card.Content>
		<form onsubmit={(e) => { e.preventDefault(); handleNext(); }} class="space-y-4">
			<div class="space-y-2">
				<Label for="name">Nom du salon *</Label>
				<Input
					id="name"
					bind:value={name}
					placeholder="Salon de coiffure Élégance"
					required
				/>
			</div>

			<div class="space-y-2">
				<Label for="address">Adresse</Label>
				<Input id="address" bind:value={address} placeholder="12 rue de la Paix" />
			</div>

			<div class="grid grid-cols-2 gap-4">
				<div class="space-y-2">
					<Label for="postalCode">Code postal</Label>
					<Input
						id="postalCode"
						bind:value={postalCode}
						placeholder="75001"
						maxlength={5}
					/>
				</div>
				<div class="space-y-2">
					<Label for="city">Ville</Label>
					<Input id="city" bind:value={city} placeholder="Paris" />
				</div>
			</div>

			<div class="grid grid-cols-2 gap-4">
				<div class="space-y-2">
					<Label for="phone">Téléphone du salon</Label>
					<Input id="phone" bind:value={phone} placeholder="01 23 45 67 89" />
				</div>
				<div class="space-y-2">
					<Label for="email">Email</Label>
					<Input id="email" type="email" bind:value={email} placeholder="contact@monsalon.fr" />
				</div>
			</div>

			<div class="bg-muted/50 flex items-center gap-2 rounded-lg p-3 text-sm">
				<Shield class="text-primary h-4 w-4 shrink-0" />
				<span class="text-muted-foreground">Vos données sont hébergées en France et protégées conformément au RGPD.</span>
			</div>

			<div class="flex justify-end pt-4">
				<Button type="submit" disabled={saving}>
					{saving ? "Enregistrement..." : "Continuer"}
				</Button>
			</div>
		</form>
	</Card.Content>
</Card.Root>
