document.addEventListener('DOMContentLoaded', async () => {
  if (!window.mermaid) return;
  try {
    mermaid.initialize({
      startOnLoad: false, securityLevel: 'strict', theme: 'base',
      themeVariables: {
        background: '#fffdf8', primaryColor:'#dcebe0', primaryTextColor:'#18362f',
        primaryBorderColor:'#176f60', lineColor:'#53635b', secondaryColor:'#f5e7c9',
        tertiaryColor:'#e9eae2', fontFamily:'system-ui, sans-serif', fontSize:'15px',
        clusterBkg:'#f9f7f1', clusterBorder:'#d5d4c9'
      },
      flowchart: { htmlLabels:false, curve:'basis', nodeSpacing:34, rankSpacing:42, useMaxWidth:true }
    });
    await mermaid.run({querySelector:'.mermaid'});
  } catch (err) {
    document.querySelectorAll('.mermaid-wrap').forEach(node => {
      if (!node.querySelector('svg')) node.setAttribute('data-render-fallback','true');
    });
    console.warn('Diagram source is available as a fallback.',err);
  }
});
