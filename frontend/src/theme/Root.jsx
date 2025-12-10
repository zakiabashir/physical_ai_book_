import React from 'react';
import Layout from '@theme/Layout';
import Chatbot from '@site/src/components/Chatbot';

export default function Root({children}) {
  return (
    <>
      <Layout>
        {children}
      </Layout>
      <Chatbot />
    </>
  );
}