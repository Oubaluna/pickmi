export interface Salon {
	id: string;
	user_id: string;
	name: string;
	address: string | null;
	city: string | null;
	postal_code: string | null;
	phone: string | null;
	ai_phone: string | null;
	email: string | null;
	ai_name: string;
	greeting_style: string;
	cancellation_hours: number;
	buffer_minutes: number;
	accept_walkins: boolean;
	handoff_phone: string | null;
	handoff_enabled: boolean;
	subscription_status: string;
	created_at: string;
	updated_at: string;
}

export interface Stylist {
	id: string;
	salon_id: string;
	name: string;
	color: string;
	is_active: boolean;
	sort_order: number;
	phone: string | null;
	specialties: string | null;
	created_at: string;
}

export interface Service {
	id: string;
	salon_id: string;
	name: string;
	category: string;
	duration_minutes: number;
	processing_minutes: number;
	price: number;
	price_max: number | null;
	is_active: boolean;
	sort_order: number;
	created_at: string;
}

export interface WeeklySchedule {
	id: string;
	stylist_id: string;
	day_of_week: number;
	is_working: boolean;
	start_time: string | null;
	end_time: string | null;
	break_start: string | null;
	break_end: string | null;
}

export interface OnboardingStatus {
	onboarding_step: number;
	onboarding_completed: boolean;
}

export interface HourItem {
	day_of_week: number;
	is_working: boolean;
	start_time: string | null;
	end_time: string | null;
	break_start: string | null;
	break_end: string | null;
}
