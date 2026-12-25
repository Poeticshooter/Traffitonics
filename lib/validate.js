'use strict';
const {SERVICE_IDS}=require('./config');
function normalizePhone(raw){if(typeof raw!=='string')return null;let d=raw.replace(/[^\d]/g,'');if(d.length===12&&d.startsWith('91'))d=d.slice(2);if(d.length===11&&d.startsWith('0'))d=d.slice(1);return /^[6-9]\d{9}$/.test(d)?d:null;}
function clean(v,max){return typeof v==='string'?v.trim().replace(/\s+/g,' ').slice(0,max):'';}
function validateLead(input){
 const body=input&&typeof input==='object'?input:{};const errors={};
 const name=clean(body.name,80);if(name.length<2)errors.name='Please enter your name.';
 const phone=normalizePhone(body.phone);if(!phone)errors.phone='Please enter a valid 10-digit mobile number.';
 const service=typeof body.service==='string'?body.service.trim():'';if(!SERVICE_IDS.includes(service))errors.service='Please choose what you are interested in.';
 const businessName=clean(body.businessName,120);
 const area=clean(body.area,80);
 const businessType=clean(body.businessType,80);
 const message=typeof body.message==='string'?body.message.trim().slice(0,1000):'';
 if(body.consent!==true)errors.consent='Please confirm we may contact you about this enquiry.';
 if(Object.keys(errors).length)return{ok:false,errors};
 return{ok:true,lead:{name,business_name:businessName||null,phone,area:area||null,business_type:businessType||null,service_interest:service,message:message||null,source:'website',status:'new'}};
}
module.exports={normalizePhone,validateLead};
