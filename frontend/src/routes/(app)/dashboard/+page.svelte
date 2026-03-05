<script lang="ts">
	import * as Card from "$lib/components/ui/card";
	import { Phone, Calendar, TrendingUp, Banknote } from "lucide-svelte";
</script>

<div class="space-y-6">
	<div>
		<h1 class="text-2xl font-bold tracking-tight">Tableau de bord</h1>
		<p class="text-muted-foreground">Bienvenue sur Pickmi, votre réceptionniste IA est active.</p>
	</div>

	<!-- Stats cards -->
	<div class="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
		<Card.Root>
			<Card.Header class="flex flex-row items-center justify-between pb-2">
				<Card.Title class="text-sm font-medium">Appels aujourd'hui</Card.Title>
				<Phone class="text-muted-foreground h-4 w-4" />
			</Card.Header>
			<Card.Content>
				<div class="text-2xl font-bold">0</div>
				<p class="text-muted-foreground text-xs">En attente de votre premier appel</p>
			</Card.Content>
		</Card.Root>

		<Card.Root>
			<Card.Header class="flex flex-row items-center justify-between pb-2">
				<Card.Title class="text-sm font-medium">RDV réservés</Card.Title>
				<Calendar class="text-muted-foreground h-4 w-4" />
			</Card.Header>
			<Card.Content>
				<div class="text-2xl font-bold">0</div>
				<p class="text-muted-foreground text-xs">Aujourd'hui</p>
			</Card.Content>
		</Card.Root>

		<Card.Root>
			<Card.Header class="flex flex-row items-center justify-between pb-2">
				<Card.Title class="text-sm font-medium">Taux de remplissage</Card.Title>
				<TrendingUp class="text-muted-foreground h-4 w-4" />
			</Card.Header>
			<Card.Content>
				<div class="text-2xl font-bold">—</div>
				<p class="text-muted-foreground text-xs">Créneaux utilisés aujourd'hui</p>
			</Card.Content>
		</Card.Root>

		<Card.Root>
			<Card.Header class="flex flex-row items-center justify-between pb-2">
				<Card.Title class="text-sm font-medium">CA estimé</Card.Title>
				<Banknote class="text-muted-foreground h-4 w-4" />
			</Card.Header>
			<Card.Content>
				<div class="text-2xl font-bold">0 €</div>
				<p class="text-muted-foreground text-xs">Aujourd'hui</p>
			</Card.Content>
		</Card.Root>
	</div>

	<!-- Empty state -->
	<Card.Root>
		<Card.Content class="flex flex-col items-center justify-center py-12">
			<Phone class="text-muted-foreground mb-4 h-12 w-12" />
			<h3 class="text-lg font-semibold">Votre réceptionniste IA est prête</h3>
			<p class="text-muted-foreground mt-1 max-w-md text-center text-sm">
				Les prochains appels et rendez-vous apparaîtront ici. Partagez votre numéro IA
				avec vos clients pour commencer à recevoir des réservations automatiques.
			</p>
		</Card.Content>
	</Card.Root>
</div>
