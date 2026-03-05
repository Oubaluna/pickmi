<script lang="ts">
	let { children } = $props();
</script>

<div class="flex min-h-screen items-center justify-center bg-muted/30 p-4">
	<div class="w-full max-w-md">
		<div class="mb-8 text-center">
			<h1 class="text-3xl font-bold tracking-tight">Pickmi</h1>
			<p class="text-muted-foreground mt-2">Réceptionniste IA pour votre salon</p>
		</div>
		{@render children()}
	</div>
</div>
