import fragment from './hero-fragment.mjs';
const host=document.querySelector('.framer-1uwa5ya-container');
if(host){
  const shell=document.createElement('div');shell.className='sb-shader';
  const fallback=document.createElement('div');fallback.className='sb-shader-fallback';shell.append(fallback);
  const engine=document.createElement('div');engine.className='sb-shader-engine';shell.append(engine);
  host.replaceChildren(shell);
  const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(!reduced)try{
    const canvas=document.createElement('canvas');canvas.setAttribute('aria-hidden','true');engine.append(canvas);
    const gl=canvas.getContext('webgl2',{alpha:false,antialias:false,depth:false,stencil:false,preserveDrawingBuffer:false,powerPreference:'high-performance'});
    if(!gl)throw Error('WebGL2 unavailable');
    const vs='#version 300 es\nin vec2 a_position;out vec2 v_uv;void main(){v_uv=a_position*.5+.5;gl_Position=vec4(a_position,0.,1.);}';
    const fs='#version 300 es\nprecision highp float;precision highp int;in vec2 v_uv;out vec4 fragColor;uniform vec2 u_resolution;uniform float u_time,u_pixelRatio,u_contrast,u_distBias,u_dither,u_ditherMode,u_exposure,u_jellify,u_loop,u_saturation,u_scale,u_seed,u_speed,u_turbAmp,u_turbFreq,u_turbIter,u_waveFreq;uniform int u_colors_length;uniform vec4 u_colors[8];uniform sampler2D u_push_buffer;\n'+fragment;
    function compile(type,source){const s=gl.createShader(type);gl.shaderSource(s,source);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));return s}
    const program=gl.createProgram();gl.attachShader(program,compile(gl.VERTEX_SHADER,vs));gl.attachShader(program,compile(gl.FRAGMENT_SHADER,fs));gl.linkProgram(program);if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));gl.useProgram(program);
    const vao=gl.createVertexArray();gl.bindVertexArray(vao);const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),gl.STATIC_DRAW);const pos=gl.getAttribLocation(program,'a_position');gl.enableVertexAttribArray(pos);gl.vertexAttribPointer(pos,2,gl.FLOAT,false,0,0);
    const loc={};function u(n){return loc[n]??(loc[n]=gl.getUniformLocation(program,n))}
    const settings={u_contrast:1.1,u_distBias:0,u_dither:.2,u_ditherMode:1,u_exposure:1.1,u_jellify:0,u_loop:0,u_saturation:1,u_scale:.42,u_seed:183,u_speed:.3,u_turbAmp:.6,u_turbFreq:.1,u_turbIter:7,u_waveFreq:3.8};
    for(const [n,v] of Object.entries(settings))gl.uniform1f(u(n),v);
    const palette=[[7,7,8],[130,186,255],[224,232,244],[130,186,255],[7,7,8]];const rgba=new Float32Array(32);palette.forEach((p,i)=>{rgba.set([p[0]/255,p[1]/255,p[2]/255,1],i*4)});gl.uniform4fv(u('u_colors[0]'),rgba);gl.uniform1i(u('u_colors_length'),5);
    // Mouse disabled in the original shader. A zero displacement buffer reproduces that state.
    const tex=gl.createTexture();gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tex);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([0,0,0,0]));gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);gl.uniform1i(u('u_push_buffer'),0);
    let width=0,height=0,pixelRatio=1,frame=0,active=true,first=true;const start=performance.now();
    function resize(){const r=host.getBoundingClientRect();pixelRatio=Math.min(devicePixelRatio||1,1.5);width=Math.round(r.width*pixelRatio);height=Math.round(r.height*pixelRatio);if(width<1||height<1)return;canvas.width=width;canvas.height=height;gl.viewport(0,0,width,height);gl.uniform2f(u('u_resolution'),width,height);gl.uniform1f(u('u_pixelRatio'),pixelRatio)}
    resize();if('ResizeObserver'in window)new ResizeObserver(resize).observe(host);else window.addEventListener('resize',resize);
    function draw(now){if(!active)return;frame=requestAnimationFrame(draw);if(!width||!height||document.hidden)return;gl.uniform1f(u('u_time'),(now-start)/1000);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);if(first){first=false;engine.classList.add('sb-live');shell.classList.add('sb-rendered');host.dataset.shaderStatus='rendering';}}
    canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();active=false;cancelAnimationFrame(frame);engine.classList.remove('sb-live');shell.classList.remove('sb-rendered');host.dataset.shaderStatus='fallback'});
    frame=requestAnimationFrame(draw);
  }catch(e){host.dataset.shaderStatus='fallback';console.warn('Original liquid shader:',e)}
}
