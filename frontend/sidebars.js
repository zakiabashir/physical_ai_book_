/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Define as many sidebars as you want.
 */
module.exports = {
  tutorialSidebar: [
    'introduction',
    {
      type: 'category',
      label: 'Chapter 1: Physical AI Foundations',
      collapsible: true,
      collapsed: false,
      items: [
        'chapter-1/lesson-1',
        'chapter-1/lesson-2',
        'chapter-1/lesson-3',
        'chapter-1/lesson-1-example',
      ],
    },
    {
      type: 'category',
      label: 'Chapter 2: Core Robotics Systems',
      collapsible: true,
      collapsed: false,
      items: [
        'chapter-2/lesson-1',
        'chapter-2/lesson-2',
        'chapter-2/lesson-3',
      ],
    },
    {
      type: 'category',
      label: 'Chapter 3: AI-Robot Intelligence',
      collapsible: true,
      collapsed: false,
      items: [
        'chapter-3/lesson-1',
        'chapter-3/lesson-2',
        'chapter-3/lesson-3',
      ],
    },
    {
      type: 'category',
      label: 'Chapter 4: Humanoid Robot Applications',
      collapsible: true,
      collapsed: false,
      items: [
        'chapter-4/lesson-1',
        'chapter-4/lesson-2',
        'chapter-4/lesson-3',
        'chapter-4/lesson-4',
      ],
    },
  ],
};