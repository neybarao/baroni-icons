import React from 'react';
import figma from '@figma/code-connect';
import { BaroniIcon } from './BaroniIcon';

// Supply the private component URL locally before running Code Connect.
// Do not commit the original Figma file URL to this public repository.
figma.connect(BaroniIcon, 'https://www.figma.com/design/FIGMA_FILE_KEY?node-id=13-31', {
  props: {
    name: figma.string('Icon'),
  },
  example: ({ name }) => <BaroniIcon name={name} />,
});

// Style and size are Figma variable modes, not component variant properties.
// They are intentionally not mapped as variants. The React defaults apply.
