'use strict';
const test=require('node:test');const assert=require('node:assert/strict');
const {validateLead,normalizePhone}=require('../lib/validate');
test('normalizes Indian mobiles',()=>{assert.equal(normalizePhone('+91 98765 43210'),'9876543210');assert.equal(normalizePhone('09876543210'),'9876543210');assert.equal(normalizePhone('12345'),null);});
test('accepts a valid free-reel lead',()=>{const r=validateLead({name:'Test Owner',phone:'9876543210',service:'free-reel',businessName:'Test Shop',area:'Wagholi',consent:true});assert.equal(r.ok,true);assert.equal(r.lead.service_interest,'free-reel');assert.equal(r.lead.status,'new');});
test('rejects missing consent and bad service',()=>{const r=validateLead({name:'Test',phone:'9876543210',service:'nope'});assert.equal(r.ok,false);assert.ok(r.errors.consent);assert.ok(r.errors.service);});
