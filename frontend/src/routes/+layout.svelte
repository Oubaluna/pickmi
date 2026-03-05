<script lang="ts">
	import "../app.css";
	import { invalidate } from "$app/navigation";
	import { onMount } from "svelte";
	import { Toaster } from "$lib/components/ui/sonner";

	let { data, children } = $props();

	onMount(() => {
		const {
			data: { subscription },
		} = data.supabase.auth.onAuthStateChange((_event: string, newSession: any) => {
			if (newSession?.expires_at !== data.session?.expires_at) {
				invalidate("supabase:auth");
			}
		});

		return () => subscription.unsubscribe();
	});
</script>

<svelte:head>
	<title>Pickmi — Réceptionniste IA pour votre salon</title>
</svelte:head>

<Toaster richColors position="top-right" />
{@render children()}
