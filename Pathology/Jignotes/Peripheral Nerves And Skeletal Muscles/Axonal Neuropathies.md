---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 991
---

# Axonal Neuropathies

Axonal neuropathies are a group of peripheral nerve disorders characterized by the primary destruction of the axon, with secondary degeneration of the myelin sheath. This pattern of injury is anatomically and pathogenetically distinct from segmental demyelination, where the primary target is the myelin sheath or the Schwann cell.

> [!warning] Diagram Alert
> Flowchart illustrating the normal peripheral nerve structure, highlighting the axon, myelin sheath, Schwann cells, and Nodes of Ranvier, branching into the distinct pathways of Wallerian degeneration and distal axonopathy

## Pathologic Reactions to Axonal Injury

The [[peripheral nervous system]] (PNS) responds to axonal injury through two primary pathogenetic mechanisms depending on the nature of the insult:

### 1. [[Wallerian Degeneration]]
This process occurs acutely following the direct transection or severe focal injury of an axon.
*   **Causes:** Knife wounds, nerve compression, traction injuries, and severe localized ischaemia.
*   **Sequence of Events:**
    1.  **Initial phase:** There is an accumulation of cellular organelles at both the proximal and distal ends of the transection site due to the interruption of [[axonal transport]].
    2.  **Disintegration:** The axon and its enclosing myelin sheath distal to the point of transection undergo complete physical disintegration up to the next node of Ranvier.
    3.  **Clearance:** [[Macrophages]] and resident [[Leprosy\|Schwann cells]] initiate robust [[Phagocytosis|phagocytosis]] to clear the myelin and axonal debris.
    4.  **Regeneration:** Axonal sprouts extend from the proximal stump. Schwann cells proliferate and align to form tubular guiding structures (Bands of BÃ¼ngner) that facilitate the growth of the regenerating axon at a rate of approximately 1 mm per day.

### 2. Axonal Degeneration (Dying-Back Axonopathy)
This is a chronic, generalized symmetric process affecting multiple nerves (presenting as a polyneuropathy).
*   **Mechanism:** The neuronal cell body is unable to maintain the metabolic demands of its most distal axonal extensions. Degeneration begins at the most distal nerve terminals and slowly progresses proximally ("dying-back" phenomenon). 
*   **Target:** The longest and largest axons are typically affected first, leading to the classic "stocking-and-glove" distribution of sensory and motor deficits.

## Etiology of Axonal Neuropathies

A wide array of systemic, metabolic, and toxic insults can lead to axonal degeneration.

*   **Metabolic and Endocrine:**
    *   [[Diabetes mellitus]]: The most common cause of generalized [[Inherited Peripheral Neuropathy|peripheral neuropathy]] (diffuse diabetic neuropathy).
    *   Uraemia: Advanced [[chronic renal failure]] leading to toxic metabolite buildup.
*   **Nutritional Deficiencies:**
    *   [[Vitamin B1|Thiamine deficiency]] (Vitamin B1): Leads to dry beriberi and Wernicke-Korsakoff syndrome.
    *   [[Vitamin B12 deficiency]]: Causes subacute combined degeneration of the spinal cord and peripheral neuropathy.
    *   [[Vitamin E#Vitamin E Deficiency|Vitamin E deficiency]]: Leads to spinocerebellar syndrome and peripheral nerve damage.
*   **Toxic:**
    *   Alcoholism: A major cause of toxic/nutritional axonopathy.
    *   [[Lead poisoning]]: Causes motor-predominant axonal neuropathy (e.g., wrist drop).
    *   Medications: Chemotherapeutic agents and certain antibiotics.
*   **Ischaemic/Vasculitic:**
    *   [[Polyarteritis nodosa]] or other forms of systemic vasculitis causing multiple nerve infarctions (mononeuritis multiplex).

> **Mnemonic:** To remember the common causes of generalized Axonal Neuropathy, use **"DANG TOXINS"**:
> **D**iabetes
> **A**lcohol
> **N**utritional (B1, B12, E)
> **G**uillain-BarrÃ© (some axonal variants exist, though primarily demyelinating)
> **T**rauma / Transection
> **O**rgan Failure (Uraemia)
> **X**-linked/Genetic
> **I**schaemia / Vasculitis
> **N**eoplasia (Paraneoplastic syndromes)
> **S**ystemic autoimmune diseases

## Complications of Defective Regeneration

### Traumatic Neuroma (Stump Neuroma)
Regeneration of a severed axon requires a clear pathway. If the process of axonal regrowth is obstructed, it leads to a non-neoplastic, reactive proliferation.
*   **Pathogenesis:** An interposed [[haematoma]] or dense fibrous scar blocks the regenerating axonal sprouts.
*   **Morphology:** The blocked axonal sprouts, along with proliferating Schwann cells and [[Scleroderma|fibroblasts]], form a disorganized, tangled nodular mass at the peripheral nerve stump.
*   **Clinical Feature:** These masses, termed traumatic neuromas, are highly innervated and notoriously exquisitely painful.

## Differentiating Axonal Degeneration vs. Segmental Demyelination

| Feature | Axonal Degeneration | Segmental Demyelination |
| :--- | :--- | :--- |
| **Primary Target** | Axon | Myelin sheath or Schwann cell |
| **Integrity of Axon** | Destroyed (distally or entirely) | Preserved |
| **Regeneration speed** | Slow (~1 mm/day) | Rapid (remyelination by Schwann cells) |
| **Muscle Impact** | Severe denervation atrophy of supplied muscle fibres | Minimal to no denervation muscle atrophy |
| **Common Causes** | Trauma, Diabetes mellitus, [[Streptococcus pyogenes#Toxins\|Toxins]], Vitamin B12 deficiency | Guillain-BarrÃ© syndrome, [[Multiple Sclerosis]] (CNS), [[Diphtheria]] toxin |

> [!warning] Diagram Alert
> Microscopic line drawing comparing a normal nerve fibre, a fibre undergoing Wallerian degeneration with fragmented distal axon and myelin, and a fibre with segmental demyelination showing bare, intact axons between myelin segments

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
        nav += "** &emsp; | &emsp; **";

        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }

        nav += "**";
        dv.paragraph(nav);

    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
