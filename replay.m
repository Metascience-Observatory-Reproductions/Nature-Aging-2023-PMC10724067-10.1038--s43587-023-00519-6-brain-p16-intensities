% Regenerate every per-cell p16 intensity in Source Data Extended Data Fig. 2, sheet
% "Extended Data Fig 2c" (15 patient columns, 2,794,379 cells), with MATLAB's default stream,
% and compare each cell with p16_intensities.csv.
% Runs in MATLAB (rng('default')) and GNU Octave (which loads the same Mersenne Twister state
% from mt19937_seed5489_state.txt).

% column letter, cells at or below 1,000, cells above 1,000; in the order the draws are made
run1 = {'F', 191343, 10932};
run2_skip = 10;
run2 = {'A', 183293, 33036; 'B', 168586, 11650; 'C', 131702, 21840; 'D', 209494, 27193; ...
        'E', 186710, 6169;  'G', 291430, 19345; 'H', 104859, 132;   'I', 132357, 1544; ...
        'J', 150266, 452;   'K', 224043, 427;   'L', 215635, 7487;  'M', 136008, 3303; ...
        'N', 191366, 43;    'O', 131244, 2490};

data = dlmread('p16_intensities.csv', ',', 1, 0);   % column 1 is the sheet row, then A..O
letters = 'ABCDEFGHIJKLMNO';
ok = 0; n = 0;

for r = 1:2
  if exist('OCTAVE_VERSION', 'builtin')
    rand('state', load('mt19937_seed5489_state.txt'));
  else
    rng('default');
  end
  if r == 1
    cols = run1;
  else
    cols = run2;
    rand(run2_skip, 1);
  end
  for k = 1:size(cols, 1)
    L = cols{k, 1}; n_low = cols{k, 2}; n_high = cols{k, 3};
    low = round(1000 * rand(n_low, 1));
    high = round(1000 + 99000 * rand(n_high, 1));
    g = [low; high];
    c = find(letters == L) + 1;
    p = data(1:numel(g), c);
    k_ok = sum(p == g);
    printf('column %s: %d of %d cells reproduced\n', L, k_ok, numel(g));
    ok = ok + k_ok; n = n + numel(g);
  end
end
printf('%d of %d cells reproduced in MATLAB/Octave (default stream, seed 5489).\n', ok, n);
if ok ~= n
  exit(1);
end
