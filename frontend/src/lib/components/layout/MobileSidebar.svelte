<script lang="ts">
	import { page } from "$app/stores";
	import {
		LayoutDashboard,
		Calendar,
		Phone,
		Settings,
		Users,
		Scissors,
		Clock,
		Bot,
	} from "lucide-svelte";

	let { onNavigate }: { onNavigate: () => void } = $props();

	const mainNav = [
		{ href: "/dashboard", label: "Tableau de bord", icon: LayoutDashboard },
		{ href: "/calendar", label: "Calendrier", icon: Calendar },
		{ href: "/calls", label: "Appels", icon: Phone },
	];

	const settingsNav = [
		{ href: "/settings", label: "Mon salon", icon: Settings },
		{ href: "/settings/equipe", label: "Mon équipe", icon: Users },
		{ href: "/settings/prestations", label: "Mes prestations", icon: Scissors },
		{ href: "/settings/horaires", label: "Mes horaires", icon: Clock },
		{ href: "/settings/ia", label: "Mon assistante IA", icon: Bot },
	];

	function isActive(href: string): boolean {
		const pathname = $page.url.pathname;
		if (href === "/settings") return pathname === "/settings";
		return pathname.startsWith(href);
	}
</script>

<div class="flex h-full flex-col">
	<div class="p-6 border-b">
		<h1 class="text-xl font-bold tracking-tight">Pickmi</h1>
		<p class="text-muted-foreground text-xs mt-0.5">Réceptionniste IA</p>
	</div>

	<nav class="flex-1 px-3 py-4 space-y-1">
		{#each mainNav as item}
			<a
				href={item.href}
				onclick={onNavigate}
				class="flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-colors {isActive(item.href)
					? 'bg-primary/10 text-primary'
					: 'text-muted-foreground hover:bg-muted hover:text-foreground'}"
			>
				<item.icon class="h-4 w-4" />
				{item.label}
			</a>
		{/each}

		<div class="pt-4">
			<p class="px-3 pb-2 text-xs font-semibold uppercase tracking-wider text-muted-foreground">
				Paramètres
			</p>
			{#each settingsNav as item}
				<a
					href={item.href}
					onclick={onNavigate}
					class="flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-colors {isActive(item.href)
						? 'bg-primary/10 text-primary'
						: 'text-muted-foreground hover:bg-muted hover:text-foreground'}"
				>
					<item.icon class="h-4 w-4" />
					{item.label}
				</a>
			{/each}
		</div>
	</nav>
</div>
