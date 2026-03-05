<script lang="ts">
	import { goto } from "$app/navigation";
	import { Button } from "$lib/components/ui/button";
	import { Menu, LogOut } from "lucide-svelte";
	import * as Sheet from "$lib/components/ui/sheet";
	import MobileSidebar from "./MobileSidebar.svelte";
	import type { User } from "@supabase/supabase-js";

	let { user, supabase }: { user: User | null; supabase: any } = $props();
	let mobileMenuOpen = $state(false);

	async function handleLogout() {
		await supabase.auth.signOut();
		goto("/auth/login");
	}
</script>

<header class="flex h-14 items-center gap-4 border-b bg-background px-4 lg:px-6">
	<Sheet.Root bind:open={mobileMenuOpen}>
		<Sheet.Trigger>
			{#snippet child({ props })}
				<button {...props} class="lg:hidden inline-flex items-center justify-center rounded-md p-2 hover:bg-muted">
					<Menu class="h-5 w-5" />
				</button>
			{/snippet}
		</Sheet.Trigger>
		<Sheet.Content side="left" class="w-64 p-0">
			<Sheet.Header class="sr-only">
				<Sheet.Title>Menu</Sheet.Title>
			</Sheet.Header>
			<MobileSidebar onNavigate={() => (mobileMenuOpen = false)} />
		</Sheet.Content>
	</Sheet.Root>

	<div class="flex-1" />

	<div class="flex items-center gap-2">
		{#if user}
			<span class="text-muted-foreground hidden text-sm sm:block">{user.email}</span>
		{/if}
		<Button variant="ghost" size="icon" onclick={handleLogout} title="Déconnexion">
			<LogOut class="h-4 w-4" />
		</Button>
	</div>
</header>
