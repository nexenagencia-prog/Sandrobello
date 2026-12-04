const host=document.querySelector('.framer-1uwa5ya-container');
if(host){
  const shell=document.createElement('div');shell.className='sb-shader';
  const fallback=document.createElement('div');fallback.className='sb-shader-fallback';shell.append(fallback);
  const engine=document.createElement('div');engine.className='sb-shader-engine';shell.append(engine);
  host.replaceChildren(shell);
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
    const base='https://framerusercontent.com/sites/5MdSY1I8wdVvK6z7RQZYrI/';
    try{
      window.process={...window.process,env:{...window.process?.env,NODE_ENV:'production'}};
      const [react,framer,liquid]=await Promise.all([import(base+'react.iNMCLRE-.mjs'),import(base+'framer.DcW1tVkY.mjs'),import(base+'LiquidGradient.DP59OK2M.mjs')]);
      react.s();react.w();react.n();framer.J();liquid.n();
      const shader=liquid.t;
      const uniforms={u_colors:{type:'array',value:['rgb(7, 7, 8)','rgb(130, 186, 255)','rgb(224, 232, 244)','rgb(130, 186, 255)','rgb(7, 7, 8)']},u_contrast:{type:'number',value:1.1},u_distBias:{type:'number',value:0},u_dither:{type:'number',value:.2},u_ditherMode:{type:'enum',value:1},u_exposure:{type:'number',value:1.1},u_jellify:{type:'boolean',value:false},u_loop:{type:'number',value:0},u_mousePersist:{type:'number',value:.8},u_mousePush:{type:'number',value:.5},u_mouseRadius:{type:'number',value:1},u_mouseStretch:{type:'number',value:0},u_saturation:{type:'number',value:1},u_scale:{type:'number',value:.42},u_seed:{type:'number',value:183},u_speed:{type:'number',value:.3},u_turbAmp:{type:'number',value:.6},u_turbFreq:{type:'number',value:.1},u_turbIter:{type:'number',value:7},u_waveFreq:{type:'number',value:3.8}};
      const root=react.r(engine);
      root.render(react.o(framer.T,{__fromCanvasComponent:true,animated:shader.animated,buffers:shader.buffers,fallbackImage:'https://framerusercontent.com/images/oNev7qRhTvb76oiIS307zc0A9YM.png?width=1040&height=1120',fragmentShader:shader.fragment,height:'100%',heightmapSource:shader.heightmapSource,mode:'progressive',mouse:shader.mouse&&{enabled:shader.mouse==='enabledByDefault'},resolutionScale:shader.resolutionScale,skipInitialFallback:false,uniforms,vertexShader:shader.vertex,width:'100%'}));
      const observer=new MutationObserver(()=>{if(engine.querySelector('canvas')){engine.classList.add('sb-live');observer.disconnect()}});
      observer.observe(engine,{childList:true,subtree:true});
    }catch(e){console.warn('Framer shader fallback:',e)}
  }
}