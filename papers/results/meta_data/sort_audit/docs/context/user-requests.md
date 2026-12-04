# What Mrinal asked for, verbatim

Extracted from OpenCode session `ses_e2fcd48cbffePcRb3ZwQo0Jd83`. Several messages were dictated,
so the wording is as spoken.

## 2026-11-12T14:39Z (message 4)

Design a prompt for an agent that is specialised in bioinformatics, statistics and particularly single cell sequencing and cell typing. I want it to look over a bunch of data from some studies looking at single cell/nucleus RNA-seq data from brains and then be able to look at the cell types that the study identified and then run our own cell typing algorithm on it from another skill. Then I basically wanted to be able to run the own cell typing and come up with a mapping first off for every single cell that was in the original paper, a l a a sort of label and a mapping for every single cell in the original paper and see what cell type that cell was mapped, what that core cell was mapped to. And then, on that mapping, sort of like take the cells, all of the cells, and run our own cell typing analysis on them and see to what level those mappings overlap, basically, to like see if cell A was called as an oligodendrocyte in first in the first paper, will it also be called as an oligodendrocyte after our analysis? And if not, what will it be called as? So we can sort of track the trajectory of cell A across things and like do this for like all whatever 100,000, 200,000 cells that are there are. It needs to also be run on an HPC, like the Nemo HPC for the crick, and it needs to be a yeah, yeah, yeah, it needs to use a Jacquard index to basically see the like degree of overlap between those two mappings, and if they and basically try to come up with a confidence interval for like how confident we are that they are the same mapping, basically. And yeah, like write a prompt for an agent that makes that skill. And then, yeah, I need to show me the prompt, and then we can run the scale.

## 2026-11-12T14:41Z (message 101)

Also before running the actual mapping and like comparing the results it also needs to run a cell ontology analysis, like it needs to do the cell ontology map because otherwise there might just be a different name and that can't that needs to be figured out as well. There's already a skill that should be for cell ontology as well on the on the GitHub repo and it needs to integrate that.

## 2026-11-12T14:42Z (message 153)

these details are all also in another session

## 2026-11-12T15:01Z (message 392)

Run all the compute on nemo please and once the skill and please use the best suggested CI for the jaccard from published data and best practices. Check the github branches for the ontology and cell typing skills, use the one that says custom on it please.

## 2026-11-12T17:39Z (message 539)

Can you use azimuth or another celltyping algo that has not yet been dispatched

## 2026-11-12T17:48Z (message 596)

Okay, so I need you to dispatch multiple sub-agents and kind of like an agents form to get a lot of things done, but not right now because we're also waiting on some data until we get that done. So, firstly, once the whole pipeline for the cell typing is ready and like the whole sort of cell typing skills and all of that stuff is ready. By the way, if you are running any workflows or want to construct any workflows or feel the need that you need to construct any workflows to run on the HPC, which you probably will, I want you to document everything that you do very clearly, including any prompts that you've used, including any context, like in a full package that can be recessed, as well as constructing the full pipeline itself using SnakeMake so that it's easy for anyone else to understand, including any humans. Now, the idea behind this is that when you look at a sorted cell, like a sorted scRNA-seq data set, i.e., they've sorted pods for neurons, for microglia, for some other cell type. You can't really trust whether or not their cell typing is good or not because there's a huge disagreement on whether what cells classify as neurons. And if you stay in only new N, you might miss all the neurons, bloody, bloody, bloody, blah. So, the idea that we've had is, or that I've had basically, is that you can, firstly, instead of trying to look at the sorted data, what you can do is run, take the full sorted data set, and without giving an agent any information on what the cells that are actually in it, can you get it to run a cell typing algorithm on the data set and then see what cells the cell typing algorithm recovers and if it recovers the same cell populations that the study actually says. And if so, with what confidence? Because then, if we do that, then we can make sure that the cell typing algorithm, that the cell sorting was done, has not included any extra cell populations, right? Because if the cell typing algorithm that we run sort of also says, oh, there's oligodendrocytes, oh, there's like other cells here, then we can be like, oh, wait, actually, the cell population that they've actually uploaded is not just pure neurons, it has other stuff in it as well. Then the other thing that we want to do is: well, what if they've not captured every single neuron? E.g., this neuron's just an example cell type, it could be any cell type. But what if they've not captured every neuron? So, the other way to do that is basically we're working on a giant pool of a whole bunch of like unsorted scRNA-seq studies, and from that pool, the reason people do cell sorting is basically so that you can get more reads and more depth of sequencing into like the cell type of interest, right? So you can get basically you can figure out what's going on in the cell type of interest more thoroughly. But the idea here is that if you pool a bunch of like SCR and AC studies together, then you get more cells of any given subtype that you're actually interested in, and then the idea being that you can actually extract, you can run cell typing on that study and kind of like pseudo-enrich, and then you can look only at the neurons that are in there and basically compare their gene expression profiles to like whatever cell-sorted neurons. And you can be like, okay, right, so does the cell typing algorithm, does the cells that it says are neurons, is that the same neurons that the stuff Are those the same as the findings in the neurons that were recovered by cell sorting? And are those populations identical? That's kind of where the Jacquard overlap and stuff like that comes in. That's what I was talking about. And we want to do this firstly on the like sorted data sets, so as in the negative kind of thing, where it's like, d have you include any population that isn't neurons, e.g.? And then we want to do it on the pool data set. The pool data set is not yet ready. It will be on NEMO sometime tomorrow morning. Need you to keep checking for that basically. But in the meantime, all of the studies that we have on the GitHub repo, we need you to basically just dispatch agents to run the full pipeline on those and do the cell typing and see if you can actually find any cell populations that aren't neurons, e.g., or micro or whatever in the sorted cell studies, if that makes sense. And yeah, for that, we need to construct the full skills pipeline before. Like, we need to have all of the skills that are necessary to do that, like, as in, like, the whatever, the correlation mapper, the whatever else, the other stuff that needs to be set up for that. So we need to have a whole bunch of skills to basically do that. And the cell typing skill is one of them, but then also, you know, the like different applications, the different ways of applying that cell typing skill will also be skills in and of themselves. And we need to make skills for both the sort of like the positive sort and the positive sort is what I'm calling like, do you recover, do you recover all neurons and the negative sort, which is that you do recover any cells that are neurons? E.g., again, it could be anything apart from neurons as well. And we need to come up with skills to run those on any given subset as well. And before that, yeah, the fully normalized data set needs to be there as well. And yeah, that's a full rant. But yeah, that's what I need you to dispatch several sub-agents to get to work on to firstly come up with an implementation plan on how to do this. Run it by me, make a full thorough spec, then come up with an implementation plan, and then actually do the implementation. Right? Go.

## 2026-11-13T08:36Z (message 707)

go go

## 2026-11-13T08:37Z (message 716)

go go

## 2026-11-13T08:39Z (message 773)

vpn back on

## 2026-11-13T09:08Z (message 849)

Check whether any of these is the pool if not then leave it for now. Make a log of everything done and push the code and records to my github branch

## 2026-11-13T09:18Z (message 964)

yes go

## 2026-11-13T09:21Z (message 1005)

OKay looks, good go

## 2026-11-13T09:39Z (message 1154)

go

## 2026-11-13T11:17Z (message 1796)

Once youre done dispatch a swarm with 20 subagents to plan and implement and then run the pool of the tier 1 and tier 2 studies on NEMO asap

## 2026-11-13T11:25Z (message 1947)

My final dataset finished running - TIER1 only
[9:51 AM]Dataset
fable5.1 skills
custom skills
clawbio skills
GSE243292 only:white_check_mark:
:dotted_line_face:
:white_check_mark:
TIER1 ALL:white_check_mark:
:white_check_mark:
:hourglass_flowing_sand:
TIER1+TIER2 ALL:white_check_mark:
:white_check_mark:
:hourglass_flowing_sand:
TIER1+TIER2_excGSE263468:white_check_mark:
:white_check_mark:
:white_check_mark: This is the status of the datasets, I think we should use TIER1+TIER2_excGSE263468 right now.

## 2026-11-13T11:31Z (message 2000)

okay then run the TIER1+TIER2 ALL

## 2026-11-13T11:36Z (message 2026)

Okay so the teams have already done the cell typing analysis on the datasets to some extent, not sure exactly what

## 2026-11-13T11:38Z (message 2034)

Okay, so basically the cell typing analysis has already sort of been done on the big data set as well as the so the all tier 1 plus tier 2 as well as the tier 1 plus tier 2 minus the the one data set that we actually need. So so, what I want you to do is do two things in parallel. So, the cell typing analysis, since it's already been done, the only thing that we really need to do is on the big data set, we need to run the cell typing analysis on only the sorted cells from the big data set. Everything else should already have been done because there's a big pool data set for the tier one plus tier two, as well as the tier one plus tier two -1 And basically, I want you to run the analysis that was described above instead of trying to do the cell typing from scratch, just try to run the analysis and do the jackhunt test and all those comparisons to actually try and figure out exactly what the level of overlap there is and yeah, produce those metrics. Basically, like inside skip the cell typing step for most of it, apart from the one data set that contains sorted neurons or the new end sorted ones because the cell typing has been done only on the new and new end ones and get to it as quickly as possible please.

## 2026-11-13T11:38Z (message 2041)

go

## 2026-11-13T11:38Z (message 2048)

go

## 2026-11-13T11:39Z (message 2055)

go

## 2026-11-13T11:44Z (message 2124)

Kill the stalled fable 5.2 subagents paused for rate limit and redistribute their jobs if still relevant

## 2026-11-13T11:54Z (message 2305)

Can you please also submit PRs for all the skills already made and stuff to main

## 2026-11-13T11:58Z (message 2373)

Again, make sure that the idea is that we're coming up with a mapping, right? So so it should be definitely cell A from the paper, what does that what does paper say it is? And cell A from the paper, what does our cell W say it is? So it's like a proper mapping and then we can do the distributions and jack card analyses. on top of that

## 2026-11-13T12:06Z (message 2609)

No dont, use the teams labels wherever possible

## 2026-11-13T12:50Z (message 2620)

go

## 2026-11-13T12:51Z (message 2641)

make sure no subagents are stalled

## 2026-11-13T13:08Z (message 2855)

Okay, integrated everything and start producing the report with figures as soon as possible

## 2026-11-13T13:11Z (message 2899)

I also want an html and pdf version of the full report with all the figures, tables and rleevant info embedded

## 2026-11-13T13:18Z (message 3046)

what about neuN expression, how does that correlate with neurons or other cell types

## 2026-11-13T13:26Z (message 3164)

One knock-on effect for you to confirm explain more

## 2026-11-13T13:31Z (message 3244)

keep as is and make report asap, what is the percentage done?

## 2026-11-13T13:36Z (message 3300)

Start work on a slide of key findings/figures that I can send to the team now

## 2026-11-13T13:38Z (message 3389)

give me the pptx or pdf slide

## 2026-11-13T13:39Z (message 3411)

one slide only

## 2026-11-13T13:47Z (message 3627)

now explain the slide to me and what it shows and the stats and why they are correct

## 2026-11-13T13:56Z (message 3766)

explain in simple terms how I should walk people through this

## 2026-11-13T13:57Z (message 3773)

ggo go

## 2026-11-13T13:57Z (message 3782)

kick stalled subagents back off

## 2026-11-13T15:53Z (message 4019)

remake the slide with the latest results, as many graphs as possible

## 2026-11-13T15:54Z (message 4026)

go
