import {resolve} from '../lib/resolve.mjs';
export default async function handler(req,res){res.setHeader('Cache-Control','no-store');if(req.method!=='GET')return res.status(405).json({status:'unresolved'});try{return res.status(200).json(await resolve(req.query.url));}catch(e){return res.status(200).json({status:'unresolved',error:e.message});}}
