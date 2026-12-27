% Regenerate the per-cell gamma-H2AX foci counts of the infected organoids in Source Data Fig. 4,
% sheet "Fig 4f" (columns Wuhan and Delta), with MATLAB's default stream, and compare each cell
% with fig4f_foci.csv. Runs in MATLAB and in GNU Octave (which loads the same Mersenne Twister
% state from mt19937_seed5489_state.txt).
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
rand(300, 1);                               % draws that match no cell of the sheet
Wuhan = [round(rand(100,1)); round(3*rand(100,1)); round(rand(200,1))];   % rows 2-401
rand(10, 1);
Wuhan = [Wuhan; round(5*rand(49,1))];       % rows 402-450, last SARS NEG row
rand(43, 1);
Wuhan = [Wuhan; round(15*rand(77,1)); round(7+2*rand(17,1))];             % rows 451-544, SARS POS
Delta = [round(rand(320,1)); round(3*rand(83,1))];                        % rows 2-404, SARS NEG
rand(87, 1);
Delta = [Delta; NaN; round(5+4*rand(60,1))];                              % row 405 not matched; rows 406-465
rand(27, 1);
Delta = [Delta; round(15*rand(42,1))];                                    % rows 466-507, SARS POS

fid = fopen('fig4f_foci.csv'); fgetl(fid);
c = textscan(fid, '%f %s %s %s %s %s %s', 'Delimiter', ','); fclose(fid);
w = str2double(c{2}); d = str2double(c{4});
ok = sum(w(1:543) == Wuhan) + sum(d(1:506) == Delta);

fprintf('%d of %d cells reproduced in MATLAB/Octave (default stream, seed 5489).\n', ok, 543 + 506);
