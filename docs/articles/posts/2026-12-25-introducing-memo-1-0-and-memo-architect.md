---
date: 2026-12-25
slug: introducing-memo-1-0-and-memo-architect
authors:
- somesh
categories:
- Model-Based Engineering
tags:
- MBSE
- Ontology
- SysML v2
- Architecture
- Traceability
- Medical Devices
- MEMO Ontology
- MEMO Architect
links:
- MEMO documentation: https://memoarchitect.com/memo/
- MEMO Architect documentation: https://memoarchitect.com/memo-architect/
- Infusion pump example: https://memoarchitect.com/memo-gpca-example/
- Surgical robotics example: https://memoarchitect.com/memo-surgical-robotics-example/
draft: false
---

# Introducing MEMO 1.0 and MEMO Architect

Medical devices today are interconnected cyber-physical systems. Their safety depends on how the hardware, the software, the people and the other systems around them work together, not on any one part alone. Over the last year, building software and hardware has become much easier, and the pace is growing exponentially. The harder question now is: how do we prove that the device is still safe?

<!-- more -->

![Cover: MEMO 1.0 and MEMO Architect. The design changed. What evidence is still valid?](../../assets/images/introducing-memo-1-0-and-memo-architect/cover.webp)

The work needed to answer that is spread across teams, documents and tools, so the impact of even a small change is hard to see. MEMO (Medical Engineering Modeling Ontology) and MEMO Architect are an open source effort to change that. MEMO gives medical device teams a shared way to describe how a device is used, how it is designed, what can go wrong and how it was tested. With everything in one model, teams can work more efficiently, build on what others have learned and see what a change really affects.

## The problem

In medical devices, safety is table stakes. Everything else comes after that. But development happens in silos. Each part may be safe on its own, and a failure can still happen at the system level, or where the device integrates with external systems. The architecture should connect it all. Too often, it is only a picture.

![It works, but is it safe? The device we build on the left, the evidence we need on the right with its missing pieces, such as code with no requirement, and between them an architecture that is only a picture](../../assets/images/introducing-memo-1-0-and-memo-architect/problem.webp)

Medical device development has a million and one problems, and no list can cover them all. But a few failure patterns show up again and again:

![Common failure patterns in medical device development: siloed development; failures between the parts; 100% traceability with links that lack meaning; code that does more than the requirements say; change that is hard to judge; startups that are code-heavy with documentation later; costly system safety analysis tools; and great technology with no proof that it is safe](../../assets/images/introducing-memo-1-0-and-memo-architect/failure-patterns.webp)

## Why MEMO

A medical device keeps changing, even after it is on the market. Each time, someone has to answer three simple questions. What changed? What else does it affect? Is the device still safe?

Today the answers are spread over many documents, and people piece them together by hand. MEMO brings them into one shared model. Think of it as a map of the device: how people use it, how it works, what could go wrong, and how it was tested.

![The shared model: how the device is used, how it behaves and how it is built feed one source of truth, which connects to risk controls, test evidence and the impact of a change](../../assets/images/introducing-memo-1-0-and-memo-architect/shared-model.webp)

With one map, two things get easier:

- **Finding what is missing.** For example, a danger that nothing protects against, or a safety feature that nobody has tested.
- **Seeing what a change affects.** Follow the links from the part that changed to everything that may need another look.

![Two checks. One follows the path from the user's need to the test evidence to find gaps. The other follows the links from a changed part to what needs review](../../assets/images/introducing-memo-1-0-and-memo-architect/checks.webp)

The map shows where to look. People still decide whether the device is safe.

## What is MEMO

MEMO stands for Medical Engineering Modeling Ontology. An ontology describes a field with two things: elements, and typed relationships that connect them. In MEMO, the elements are things like a hazard, a risk control, a component or a test. The relationships say exactly how they connect: a risk control *mitigates* a hazard, a component *implements* the control, and a test *verifies* it. Because every element and every link has a clear type, all teams mean the same thing, and a computer can check what is missing or doesn’t fit.

MEMO is free and open source. It builds on three ideas that engineers already use:

- **MBSE (model-based systems engineering).** Describe the whole system in one connected model, not in dozens of separate documents.
- **Arcadia.** Design step by step, from what people need to how the device is built.
- **System as code.** Write the model as text, the way software is written, so every change can be tracked, reviewed and checked. MEMO does this with SysML v2, a standard language for describing systems.

MEMO’s structure is inspired by Arcadia, a method developed at Thales for designing complex systems. The main idea is simple: understand the need before choosing the solution. Start with what people are trying to do. Then work out what the system has to do, how its parts share the work, and how to build it.

MEMO follows the same path in five layers: operational, functional, logical, implementation and realization. It then adds what a medical device needs. Requirements, safety risk, cybersecurity, human factors, and verification and validation run across every layer, so safety is not a separate document at the end.

![The MEMO architecture and assurance V-model, inspired by the Arcadia framework: operational, functional, logical, implementation and realization layers, with requirements, safety and risk, cybersecurity, human factors and V&V across them](../../assets/images/introducing-memo-1-0-and-memo-architect/v-model.webp)

You don’t need a two-year “transformation” to adopt this. Take one use case and run it through the layers. Or start with the layer that is already mature in your team, and gradually connect the dots.

## Start with a use case

MEMO starts from how the device is used, not from a list of requirements. Take a patient-controlled pain pump:

1. **Use case:** the patient asks for an extra dose.
2. **Scenario:** they ask again too soon, while the lockout is active.
3. **Function:** the pump checks the limits and rejects the request.
4. **Architecture:** one software component owns that check.
5. **Risk:** the hazard is an overdose, and the lockout is the control.
6. **Verification:** a test shows no dose starts during lockout.

![A pain pump use case followed through scenario, function, architecture, risk and verification](../../assets/images/introducing-memo-1-0-and-memo-architect/use-case-thread.webp)

Now add a touchscreen as a second way to ask for a dose. The old test used the button. It still passes, and the matrix still shows the requirement as covered. But nobody has tested the touchscreen path.

![The dose button path to the lockout is tested; the touchscreen path added later is not](../../assets/images/introducing-memo-1-0-and-memo-architect/untested-path.webp)

Every function did its job. The gap is in the system. When the scenario, the design and the test are connected in one model, you have a real chance of seeing it in the design review and not in the field.

## Why SysML v2 and an ontology

Most architecture and design diagrams today are just images. You can look at them, but you can’t ask them a question. Which parts does this change touch? Which risk control depends on this sensor? A picture can’t answer that.

SysML v2 changes this. The design becomes a model, and the diagrams are views of that model. So you can query it, check it, and follow a connection from one end to the other.

The model is also written as text, so everything that works for software now works for system design. Keep it in Git, compare versions line by line, review changes in a pull request, and run checks automatically on every change. AI tools can read it and work with it too, because it is text and not a picture.

But SysML v2 is a general language. It can describe a car, a satellite or an infusion pump, and it doesn’t know what a hazard or a risk control is. That is what the MEMO ontology adds: the medical device terms, and the rules for how they connect.

![SysML v2 gives the language, MEMO adds medical device terms, and a check then finds the gaps](../../assets/images/introducing-memo-1-0-and-memo-architect/meaning.webp)

Once the meaning is there, you can check it. Run `memo validate` and it can tell you a hazard has no risk control, or a risk control has no verification. We already compile our code. Why not check the safety argument the same way?

It also helps with the blank canvas. MEMO comes with layers, viewpoints and a starting method, so you don’t have to invent one. It is built to support work to ISO 14971, IEC 62304 and ISO/IEC/IEEE 42010.

## MEMO Architect

Modeling with an ontology and SysML v2 is a strong core, but it is not enough for wider adoption beyond the systems and architecture teams. So how can we build on this core and make it useful for everyone else?

By following the same philosophy that MEMO promotes: start with what people need to do. Look at the work each team does, from hardware and software to risk, test, quality and regulatory, and find how to make it easier and better. Then give them a tool that lets them do it without spending months in training sessions.

This is where MEMO Architect comes in. Teams can explore the system, follow a need all the way to its test evidence, see what is missing, and produce design history documents, all from the same model.

![The MEMO Architect home page for the example infusion pump, with four small tiles below. Operative flow: how it is used. BDD: what it is made of. IBD: how the parts connect. Document: built from the model](../../assets/images/introducing-memo-1-0-and-memo-architect/architect.webp)

It works on the same source files, so there is no second model to keep in sync.

![What teams can do in MEMO Architect, grouped by MEMO layer. The device, layer by layer: operational, functional, logical, implementation and realization. Across every layer: requirements, safety risk, cybersecurity, human factors, and verification and validation](../../assets/images/introducing-memo-1-0-and-memo-architect/layers.webp)

The same model also drives a set of built-in features:

![What comes built in with MEMO Architect: design history files from 70+ ready-made templates, generated diagrams, interface documents, impact analysis, traceability, rule checks, Jupyter notebooks, coupling matrix, dashboards, safety risk, cyber risk, SBOM and SOUP, hardware BOM, a knowledge base, and an AI assistant with MCP](../../assets/images/introducing-memo-1-0-and-memo-architect/features.webp)

## What it does not do

MEMO is a methodology, a structured way of thinking and working, and a tool that helps you do it. It does not make a device safe, and it does not prove that AI-written code is safe. It can show you what is missing, like a hazard with no risk control or a risk control with no test. It can’t tell you whether that control or test is good enough. People still have to decide that.

MEMO’s north star is to highlight risks and failures automatically, based on how the product is actually implemented. We are not quite there (yet!). It still needs human input, so you are not off the hook just yet.

So MEMO doesn’t solve the whole problem. It is a step toward breaking the silos in device development, so that every team, from clinical and systems to hardware, software, risk, cybersecurity, test, quality and regulatory, works from the same picture of the device.

## Try it

Two worked examples open in your browser, with nothing to install:

- **Infusion pump (GPCA):** [live demo](https://memoarchitect.com/memo-gpca-example/) and [source](https://github.com/memoarchitect/memo-gpca-example)
- **Surgical robotics:** [live demo](https://memoarchitect.com/memo-surgical-robotics-example/) and [source](https://github.com/memoarchitect/memo-surgical-robotics-example)

To use it on your own device, everything is open source:

- **MEMO, the ontology:** [github.com/memoarchitect/memo](https://github.com/memoarchitect/memo)
- **MEMO Architect, the tool:** [github.com/memoarchitect/memo-architect](https://github.com/memoarchitect/memo-architect)
- **Guides and docs:** [memoarchitect.com](https://memoarchitect.com/)

Start small. Pick one use case that matters and take it all the way from hazard to evidence.

## Let’s build the future of MEMO together

MEMO will only get better with help from the people who build these devices every day. Once you have tried it, share your thoughts:

- What did you like?
- What is missing?
- What is confusing, or just wrong?
- What would make your team use it?

Join the conversation in the [MEMO community discussions](https://github.com/memoarchitect/community/discussions). Questions, ideas and disagreements are all welcome.

*MEMO is a community open source project. It is not sponsored or endorsed by the author’s employer or any other commercial entity.*
