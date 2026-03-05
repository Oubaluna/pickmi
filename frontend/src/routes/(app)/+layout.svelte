<script lang="ts">
	import Sidebar from "$lib/components/layout/Sidebar.svelte";
	import TopBar from "$lib/components/layout/TopBar.svelte";

	let { data, children } = $props();
</script>

<div class="flex h-screen">
	<Sidebar />
	<div class="flex flex-1 flex-col overflow-hidden">
		<TopBar user={data.user} supabase={data.supabase} />
		<main class="flex-1 overflow-y-auto p-4 lg:p-6">
			{@render children()}
		</main>
	</div>
</div>
