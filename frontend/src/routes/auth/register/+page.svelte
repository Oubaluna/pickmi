<script lang="ts">
	import { goto } from "$app/navigation";
	import { Button } from "$lib/components/ui/button";
	import * as Card from "$lib/components/ui/card";
	import { Input } from "$lib/components/ui/input";
	import { Label } from "$lib/components/ui/label";
	import { toast } from "svelte-sonner";

	let { data } = $props();

	let email = $state("");
	let password = $state("");
	let confirmPassword = $state("");
	let loading = $state(false);

	async function handleRegister() {
		if (!email || !password) {
			toast.error("Veuillez remplir tous les champs");
			return;
		}
		if (password !== confirmPassword) {
			toast.error("Les mots de passe ne correspondent pas");
			return;
		}
		if (password.length < 6) {
			toast.error("Le mot de passe doit contenir au moins 6 caractères");
			return;
		}

		loading = true;
		const { error } = await data.supabase.auth.signUp({
			email,
			password,
			options: {
				emailRedirectTo: `${window.location.origin}/auth/callback`,
			},
		});
		loading = false;

		if (error) {
			toast.error(error.message === "User already registered"
				? "Un compte existe déjà avec cet email"
				: "Erreur lors de la création du compte");
			return;
		}

		toast.success("Compte créé ! Vérifiez votre email pour confirmer.");
		goto("/");
	}
</script>

<Card.Root>
	<Card.Header>
		<Card.Title class="text-xl">Créer un compte</Card.Title>
		<Card.Description>Commencez à configurer votre réceptionniste IA</Card.Description>
	</Card.Header>
	<Card.Content>
		<form onsubmit={(e) => { e.preventDefault(); handleRegister(); }} class="space-y-4">
			<div class="space-y-2">
				<Label for="email">Email</Label>
				<Input id="email" type="email" placeholder="salon@exemple.fr" bind:value={email} />
			</div>
			<div class="space-y-2">
				<Label for="password">Mot de passe</Label>
				<Input id="password" type="password" placeholder="Minimum 6 caractères" bind:value={password} />
			</div>
			<div class="space-y-2">
				<Label for="confirmPassword">Confirmer le mot de passe</Label>
				<Input
					id="confirmPassword"
					type="password"
					placeholder="Confirmez votre mot de passe"
					bind:value={confirmPassword}
				/>
			</div>
			<Button type="submit" class="w-full" disabled={loading}>
				{loading ? "Création en cours..." : "Créer mon compte"}
			</Button>
		</form>
	</Card.Content>
	<Card.Footer class="justify-center">
		<p class="text-muted-foreground text-sm">
			Déjà un compte ?
			<a href="/auth/login" class="text-primary underline-offset-4 hover:underline">
				Se connecter
			</a>
		</p>
	</Card.Footer>
</Card.Root>
