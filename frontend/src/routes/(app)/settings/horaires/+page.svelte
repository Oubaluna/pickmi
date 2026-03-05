<script lang="ts">
	import * as Card from "$lib/components/ui/card";
	import { Button } from "$lib/components/ui/button";
	import { toast } from "svelte-sonner";

	const { data } = $props();
</script>

<div class="space-y-6">
	<div>
		<h1 class="text-2xl font-bold tracking-tight">Mes horaires</h1>
		<p class="text-muted-foreground">
			Gérez les horaires de travail par coiffeur
		</p>
	</div>

	<Card.Root>
		<Card.Content class="py-8 text-center">
			<p class="text-muted-foreground">
				La gestion détaillée des horaires par coiffeur sera disponible dans la prochaine mise à jour.
				Vous pouvez modifier les horaires via les paramètres de chaque coiffeur.
			</p>
		</Card.Content>
	</Card.Root>
</div>
