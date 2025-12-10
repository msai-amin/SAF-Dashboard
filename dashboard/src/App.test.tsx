// Quick test to verify React is rendering
// This file can be deleted after confirming the app works

import { render } from '@testing-library/react';
import App from './App';

test('App renders', () => {
  const { container } = render(<App />);
  expect(container).toBeTruthy();
});

