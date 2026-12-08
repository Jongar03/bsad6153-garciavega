Adds a bounded weekly football shortlist and a human review queue. The fixed workflow reuses M5 reads, makes at most one free-model call to choose constrained review angles, validates cited match IDs, and saves only pending proposals. Separate database permissions prevent the agent from approving proposals or changing football data.

Evaluation reproduced incorrect model-written row counts and a 192-row response hitting its token limit. Broad statistical answers now render directly from SQL rows, eliminating that transcription step. The initial 15-question run and nine targeted reruns are preserved; Q06 now returns all 192 rows in one model call instead of failing after two.

Validation: all 51 automated tests passed. All 15 golden questions and nine affected reruns completed with $0 reported API cost. Human grades remain blank. The repeated amplification test avoided the output limit but selected the wrong metric; that residual failure is explicitly documented.

Draft remaining work: configure the private agent connection, execute live agent/permission checks, annotate the live traces, finish red-team runs including two student-authored inputs, record the student's grades/review and screencast. This PR depends on the M5 branch and is not ready to merge.
