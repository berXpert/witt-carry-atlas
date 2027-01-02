# wittpath · maintaining a learning trajectory

**Keep one set of model parameters for the optimizer and learn a second set of scales for computation.** In six matched nanochat runs, the scales changed thousands of times with byte-identical final parameters. The new block allocator also recovered most of the quality lost in the previous compression study.

[Findings and benchmarks](FINDINGS.md) · [How the trajectory test works](TRAJECTORY.md) · [Environment and replay](REPLAY.md) · [Recorded evidence](results/)

| Goal | API and examples |
|---|---|
| Change execution scales without replacing optimizer parameters | [frame_model, discover, install_, materialize](wittpath/frames.py) |
| Compare how candidate models learn over several steps | [select_path](wittpath/selection.py) and [nanochat selection](examples/select.py) |
| Fit a compact model with a minimum budget per block | [allocate_blocks and fit_blocks](BUDGET.md) |
| Store two activation codes per byte | [pack4 and Packed4](wittpath/packing.py) |
| Adapt multiple layers of GPT-2 or nanochat | [ProjectionStack and discover_stack_scale](STACK.md) |
| Adapt the final feedforward projection in local Qwen3 | [InternalAdapter](INTERNAL.md) |

## Try it offline

In the extracted demo use Python 3.12 with PyTorch, NumPy and SciPy. All nine research wheels are included. The [synthetic demo](examples/demo.py) selects a representation by simulating future training and compares it to optimizing the folded weights. The four score reports also work with standard Python alone in a source checkout. To build from source see [setup](REPLAY.md).

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo
python3 -B -m examples.report
python3 -B -m examples.budget_report
python3 -B -m examples.stack_report
python3 -B -m examples.internal_report
python3 -B -m unittest discover -s tests -v
~~~

## Use a representation in your own training loop

The model must contain independent factorized `wittalgebra.observe.IOProjection` layers, as returned by the earlier projection fit. This single-snapshot operation also works at the end of training.

~~~python
from wittpath import frame_model, discover, install_, materialize, simulate

model = frame_model(fitted_model)
choice = discover(model, lambda m: m(training_inputs), bits=4)
install_(model, choice.values)
with simulate(model, bits=4):
    approximate = model(evaluation_inputs)
deployed = materialize(model)
~~~

For online discovery, build AdamW on the framed copy first. Supply the live optimizer and a callback taking a private copy of the model, optimizer and a step index. Use only extra training batches in the callback. The optimizer continues to update the canonical parameters.

~~~python
choice = discover(model, probe, optimizer=optimizer, advance=advance,
                  horizons=(0, 1, 3), bits=4)
install_(model, choice.values)
~~~

See [complete training code](examples/trajectory.py) and the [scope and numerical assumptions](TRAJECTORY.md). The implementation targets deterministic CPU FP32 or FP64 models. It requires one probe visit per factorized module and makes a temporary model copy. Use ordinary forward calls on canonical inputs. Custom modules, tied factors, training-time quantization and distributed optimizer state are outside the tested scope.

## Use a trained checkpoint

The local demo includes two seed-35 compact subword checkpoints and the train-only vocabulary. Once the [pinned nanochat source](REPLAY.md) and tokenizers are available, no corpus or pretrained download is needed for generation.

~~~sh
export PYTHONPATH=.:dist/upstream NANOCHAT_DTYPE=float32
python3 -B -m examples.large_demo --temperature .8 --seed 42 --steps 32
python3 -B -m examples.large_demo --path dist/trajectory-power-35.pt
~~~

The first checkpoint uses the half-share block floor and final calibration. The second uses the previous global allocation with online scales. Both store folded floating-point weights. The extra scales file records the latter's final scale vectors. These are short language-model experiments and the generated text can be repetitive. The package contains no pretrained weights, raw text, private model caches or third-party nanochat source.
