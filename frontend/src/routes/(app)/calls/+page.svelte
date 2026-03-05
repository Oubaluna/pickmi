<script lang="ts">
	import * as Card from "$lib/components/ui/card";
	import { Phone } from "lucide-svelte";
</script>

<div class="space-y-6">
	<div>
		<h1 class="text-2xl font-bold tracking-tight">Appels</h1>
		<p class="text-muted-foreground">Historique des appels gérés par votre IA</p>
	</div>

	<Card.Root>
		<Card.Content class="flex flex-col items-center justify-center py-12">
			<Phone class="text-muted-foreground mb-4 h-12 w-12" />
			<h3 class="text-lg font-semibold">Aucun appel pour le moment</h3>
			<p class="text-muted-foreground mt-1 text-center text-sm">
				Les appels reçus par votre réceptionniste IA apparaîtront ici
				avec leur transcription et résumé.
			</p>
		</Card.Content>
	</Card.Root>
</div>
