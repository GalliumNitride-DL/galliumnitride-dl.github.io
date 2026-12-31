import React, {useEffect, useMemo, useRef, useState} from 'react';
import {useActiveVersion} from '@docusaurus/plugin-content-docs/client';
import Link from '@docusaurus/Link';
import {Icon, useChinese} from '../../components/Site';

type Entry={page:string; title:string; url:string; terms:string};
function score(row:Entry,query:string) {
  const key = row.url.split('#')[1]?.toLowerCase();
  const title = row.title.toLowerCase();
  const body = row.terms.toLowerCase();
  const page = row.page.toLowerCase();
  if (query === key || query === title) return 100;
  if (key?.startsWith('ref-') && title.includes(query)) return 88;
  if (title.startsWith(query)) return 90;
  if (title.includes(query)) return 80;
  if (body.startsWith(query)) return 75;
  if (body.includes(query+'(') || body.includes(query+':')) return 65;
  if (body.includes(query)) return 50;
  const words=query.split(/\s+/);
  if (words.length>1 && words.every(w=>page.includes(w)||title.includes(w)||body.includes(w)))
    return 15 + words.filter(w=>title.includes(w)).length*8;
  return 0;
}

export default function SearchBar() {
  const cn=useChinese();
  const version=useActiveVersion(undefined);
  const archive=version && version.name!=='current' ? version.name : '';
  const source=(archive?'/editions/'+archive:'')+'/search/'+(cn?'zh-Hans':'en')+'.json';
  // A version or language switch invalidates the cached rows and any pending fetch.
  return <EditionSearch key={source} cn={cn} source={source} prefix={archive?'/'+archive:''}/>;
}

function EditionSearch({cn,source,prefix}:{cn:boolean;source:string;prefix:string}) {
  const [rows,setRows]=useState<Entry[]>();
  const [failed,setFailed]=useState(false);
  const [q,setQ]=useState('');
  const [index,setIndex]=useState(0);
  const dialog=useRef<HTMLDialogElement>(null);
  const box=useRef<HTMLInputElement>(null);
  const label=cn?'搜索文档':'Search docs';
  const open=()=>{
    if (dialog.current?.open) return;
    setQ(''); setIndex(0); setFailed(false);
    dialog.current?.showModal();
    box.current?.focus();
    if(!rows) fetch(source)
      .then(r=>{if(!r.ok) throw Error('Search unavailable'); return r.json();})
      .then(setRows).catch(()=>setFailed(true));
  };
  useEffect(()=>{
    const handler=(e:KeyboardEvent)=>{
      if ((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'&&!e.isComposing) {
        e.preventDefault();
        if (dialog.current?.open) dialog.current.close(); else open();
      }
    };
    document.addEventListener('keydown',handler);
    return ()=>document.removeEventListener('keydown',handler);
  },[rows,cn]);
  const results=useMemo(()=>{
    const query=q.trim().toLowerCase();
    if(!rows||!query) return [];
    return rows.map(row=>({row,weight:score(row,query)})).filter(r=>r.weight>0)
      .sort((a,b)=>b.weight-a.weight).slice(0,12).map(r=>r.row);
  },[rows,q]);
  useEffect(()=>{
    dialog.current?.querySelector('[aria-selected=true]')?.scrollIntoView({block:'nearest'});
  },[index,results]);
  const hint = failed ? (cn?'无法读取搜索索引，请重新打开。':'Could not load the search index. Reopen to retry.') :
    !rows ? (cn?'正在加载…':'Loading…') :
    q.trim() ? (cn?'没有结果，请换个关键词。':'No matches. Try a shorter keyword.') :
    (cn?'试试「相机」「场景深度」或 OnRespawn':'Try “camera”, “scene depth”, or “OnRespawn”');
  return <>
    <button type="button" className="search-launch" aria-label={label} onClick={open}>
      <Icon name="search" size={17}/><span>{label}</span><kbd>Ctrl K</kbd>
    </button>
    <dialog className="doc-search" ref={dialog} aria-label={label} onClick={e=>{if(e.target===e.currentTarget)dialog.current?.close();}}>
      <div className="query-field">
        <Icon name="search"/>
        <input role="combobox" ref={box} aria-label={label} placeholder={label} aria-controls="docs-results"
          aria-expanded={!!results.length} aria-activedescendant={results.length?'result-'+index:undefined}
          value={q} onChange={e=>{setQ(e.target.value);setIndex(0);}}
          onKeyDown={e=>{
            if(e.nativeEvent.isComposing||!results.length) return;
            if (e.key==='Enter'){
              e.preventDefault();
              dialog.current?.querySelector<HTMLElement>('#result-'+index)?.click();
            } else if (['ArrowDown','ArrowUp'].includes(e.key)){
              e.preventDefault();
              setIndex((index+(e.key==='ArrowDown'?1:-1)+results.length)%results.length);
            }
          }}/>
        <button type="button" aria-label={cn?'关闭':'Close'} onClick={()=>dialog.current?.close()}><Icon name="close"/></button>
      </div>
      <div className="query-results" role="listbox" aria-label={label} id="docs-results">
        {!results.length && <div className="query-tip">{hint}</div>}
        {results.map((r,i)=><Link role="option" id={'result-'+i} key={r.url} aria-selected={i===index} to={prefix+r.url}
          onClick={()=>dialog.current?.close()} onMouseMove={()=>setIndex(i)}>
          <span>{r.title}</span><small>{r.page===r.title?(r.url.split('/')[1]||r.page):r.page}</small>
        </Link>)}
      </div>
    </dialog>
  </>;
}
