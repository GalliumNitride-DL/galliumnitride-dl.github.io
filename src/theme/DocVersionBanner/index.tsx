import React from 'react';
import Link from '@docusaurus/Link';
import {
  useActiveDocContext, useDocsPreferredVersion, useDocsVersion, useLatestVersion,
} from '@docusaurus/plugin-content-docs/client';
import {useChinese} from '../../components/Site';

export default function DocVersionBanner() {
  const version = useDocsVersion();
  const latest = useLatestVersion(undefined);
  const {alternateDocVersions} = useActiveDocContext(undefined);
  const {savePreferredVersionName} = useDocsPreferredVersion(undefined);
  const cn = useChinese();
  if (version.version === latest.name) return null;
  const url = alternateDocVersions[latest.name]?.path ??
    latest.docs.find(doc => doc.id === latest.mainDocId)!.path;
  return <aside className="archive-notice">
    {cn ? `您正在阅读 DLFC 关卡编辑器 ${version.label} 的文档。` :
      `You're reading the documentation for DLFC Level Editor ${version.label}. `}
    <Link to={url} onClick={() => savePreferredVersionName(latest.name)}>
      {cn ? '查看最新版本' : 'View the latest version'}
    </Link>
  </aside>;
}
