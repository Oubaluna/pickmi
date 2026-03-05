<script lang="ts">
	import { goto } from "$app/navigation";
	import { Button } from "$lib/components/ui/button";
	import * as Card from "$lib/components/ui/card";
	import { Input } from "$lib/components/ui/input";
	import { Label } from "$lib/components/ui/label";
	import { Separator } from "$lib/components/ui/separator";
	import { toast } from "svelte-sonner";

	let { data } = $props();

	let email = $state("");
	let password = $state("");
	let loading = $state(false);
	let magicLinkSent = $state(false);

	async function handleLogin() {
		if (!email || !password) {
			toast.error("Veuillez remplir tous les champs");
			return;
		}
		loading = true;
		const { error } = await data.supabase.auth.signInWithPassword({ email, password });
		loading = false;

		if (error) {
			toast.error("Email ou mot de passe incorrect");
			return;
		}

		goto("/");
	}

	async function handleMagicLink() {
		if (!email) {
			toast.error("Veuillez entrer votre adresse email");
			return;
		}
		loading = true;
		const { error } = await data.supabase.auth.signInWithOtp({
			email,
			options: { emailRedirectTo: `${window.location.origin}/auth/callback` },
		});
		loading = false;

		if (error) {
			toast.error("Erreur lors de l'envoi du lien magique");
			return;
		}

		magicLinkSent = true;
		toast.success("Lien de connexion envoyé par email !");
	}
</script>

<Card.Root>
	<Card.Header>
		<Card.Title class="text-xl">Connexion</Card.Title>
		<Card.Description>Connectez-vous à votre espace salon</Card.Description>
	</Card.Header>
	<Card.Content>
		{#if magicLinkSent}
			<div class="space-y-4 text-center">
				<p class="text-muted-foreground">
					Un lien de connexion a été envoyé à <strong>{email}</strong>.
					Vérifiez votre boîte de réception.
				</p>
				<Button variant="outline" onclick={() => (magicLinkSent = false)}>
					Retour
				</Button>
			</div>
		{:else}
			<form onsubmit={(e) => { e.preventDefault(); handleLogin(); }} class="space-y-4">
				<div class="space-y-2">
					<Label for="email">Email</Label>
					<Input id="email" type="email" placeholder="salon@exemple.fr" bind:value={email} />
				</div>
				<div class="space-y-2">
					<Label for="password">Mot de passe</Label>
					<Input id="password" type="password" placeholder="Votre mot de passe" bind:value={password} />
				</div>
				<Button type="submit" class="w-full" disabled={loading}>
					{loading ? "Connexion..." : "Se connecter"}
				</Button>
			</form>

			<div class="my-4 flex items-center gap-3">
				<Separator class="flex-1" />
				<span class="text-muted-foreground text-sm">ou</span>
				<Separator class="flex-1" />
			</div>

			<Button variant="outline" class="w-full" onclick={handleMagicLink} disabled={loading}>
				Recevoir un lien de connexion par email
			</Button>
		{/if}
	</Card.Content>
	<Card.Footer class="justify-center">
		<p class="text-muted-foreground text-sm">
			Pas encore de compte ?
			<a href="/auth/register" class="text-primary underline-offset-4 hover:underline">
				Créer un compte
			</a>
		</p>
	</Card.Footer>
</Card.Root>
