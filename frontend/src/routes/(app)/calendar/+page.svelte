<script lang="ts">
	import * as Card from "$lib/components/ui/card";
	import { Calendar } from "lucide-svelte";
</script>

<div class="space-y-6">
	<div>
		<h1 class="text-2xl font-bold tracking-tight">Calendrier</h1>
		<p class="text-muted-foreground">Vue des rendez-vous par coiffeur</p>
	</div>

	<Card.Root>
		<Card.Content class="flex flex-col items-center justify-center py-12">
			<Calendar class="text-muted-foreground mb-4 h-12 w-12" />
			<h3 class="text-lg font-semibold">Calendrier à venir</h3>
			<p class="text-muted-foreground mt-1 text-center text-sm">
				La vue calendrier multi-coiffeurs sera disponible dans la prochaine mise à jour.
			</p>
		</Card.Content>
	</Card.Root>
</div>
