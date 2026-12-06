# Scoring Model

Each indicator is supplied as an integer level from 0 through 4. The configured
weight sets how much that indicator contributes to the score. At level 0 it
contributes zero points; at level 4 it contributes its full configured weight.
The weighted points are rescaled to a 0–100 range.

If an indicator is missing, its weight is omitted and the remaining weights
are renormalized. The output names excluded indicators and the amount of
weight used. If no configured indicator has a value, no score is produced.

The zone boundaries and weights in `config.yaml` are example model choices.
They are not empirically calibrated, and the model does not estimate the
probability or timing of a market decline. Users should define each indicator,
its data source, and its scoring rubric before relying on a score.
