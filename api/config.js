'use strict';
const {getConfig}=require('../lib/config');
module.exports=(req,res)=>{if(req.method!=='GET'){res.setHeader('Allow','GET');return res.status(405).json({error:'Method not allowed'});}res.setHeader('Cache-Control','public, max-age=300');return res.status(200).json(getConfig());};
