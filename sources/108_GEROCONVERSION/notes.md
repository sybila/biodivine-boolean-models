### Modifications

The constant update functions of the following variables are erased, since they are effectively inputs: `GF`, `Insulin`. Input `Therapy` is removed completely because it is unused.

### Declared and effective regulators

The symbolic audit of `source.ginsim.zginml` found 1 inactive declared edge: `Therapy -> mTORC1_S6K1`. This edge cannot change the target's update function and may be omitted by Boolean export or minimization.
