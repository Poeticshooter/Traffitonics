'use strict';
const SERVICES=[
 {id:'gbp',label:'Google Business Profile Optimisation',blurb:'Categories, services, photos, posts and review replies — so nearby customers find you on Google Maps first.'},
 {id:'social-media',label:'Social Media Management',blurb:'A steady, planned presence on Instagram and Facebook, written in your voice and posted on schedule.'},
 {id:'reels',label:'Reels & Short Video',blurb:'Shot at your shop, edited for attention, captioned for silent viewing. Real business, real people.'},
 {id:'ads',label:'Google & Meta Ads',blurb:'Small, targeted campaigns for calls, WhatsApp chats and walk-ins. Ad spend is always separate and set by you.'},
 {id:'local-seo',label:'Local SEO',blurb:'The basics done properly: local keywords, consistent listings and pages that answer what nearby customers search.'},
 {id:'website',label:'Websites',blurb:'Fast, mobile-first websites with WhatsApp enquiry built in — no bloated templates, no monthly lock-in tricks.'},
 {id:'branding',label:'Branding',blurb:'Logo, colours and a simple brand kit your shop board, packaging and socials can all share.'}
];
const SERVICE_IDS=['free-reel','growth-package',...SERVICES.map(s=>s.id),'not-sure'];
const DEFAULT_WHATSAPP='919579171771';
function normalizeWhatsapp(raw){if(typeof raw!=='string')return null;const d=raw.replace(/[^\d]/g,'');if(/^[6-9]\d{9}$/.test(d))return '91'+d;if(/^\d{11,15}$/.test(d))return d;return null;}
function getConfig(env=process.env){return{business:{name:'Traffitonics',tagline:'We Drive Digitally',phoneDisplay:'+91 95791 71771',phoneHref:'tel:+919579171771',areas:['Wagholi','Kharadi','Hadapsar','East Pune']},whatsappNumber:normalizeWhatsapp(env.WHATSAPP_NUMBER)||DEFAULT_WHATSAPP,services:SERVICES,package:{name:'Local Growth Package',priceRange:'₹4,999–₹7,499/month',includes:['Google Business Profile optimisation','8 creatives per month','4 reels per month','WhatsApp follow-up support','Monthly performance report'],note:'Ad spend is excluded and paid directly to Google/Meta at a budget you set.'}};}
function dbConfigured(env=process.env){return Boolean(env.SUPABASE_URL&&env.SUPABASE_SERVICE_ROLE_KEY);}
module.exports={SERVICES,SERVICE_IDS,DEFAULT_WHATSAPP,normalizeWhatsapp,getConfig,dbConfigured};
