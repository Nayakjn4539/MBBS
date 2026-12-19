---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1005
---

# Dermatomyositis

_Please independently verify the detailed clinical, pathogenetic, and morphological features described below, as this information is drawn from external medical knowledge to provide a comprehensive response; the provided texts predominantly cover the immunological and autoantibody profile of this condition._

### Definition and Overview

`Dermatomyositis is an acquired `inflammatory myopathy characterized by progressive proximal muscle weakness and characteristic cutaneous manifestations. It is a systemic autoimmune disease that can affect both children and adults and is recognized as a distinct entity from other myopathies like [[Polymyositis]].

### Autoantibody Profile and Immunopathology

Patients with `Dermatomyositis` typically show a strong autoimmune serological profile.

- **ANA:** `Antinuclear antibodies are frequently positive.
- **Myositis-Specific Antibodies:** There are several characteristic `autoantibodies associated with both `Dermatomyositis`and`Polymyositis`.

| Autoantibody   | Target / Description                            | Clinical Association                                   |
| :------------- | :---------------------------------------------- | :----------------------------------------------------- |
| **`Anti-Jo-1** | Directed against `t-RNA histidyl synthetase     | Characteristic of `Polymyositis` and `Dermatomyositis` |
| **`Anti-SRP**  | Directed against signal recognition protein | Characteristic of `Polymyositis` and `Dermatomyositis` |
| **`Anti-Mi-2** | Nuclear helicase protein                        | Characteristic of `Polymyositis` and `Dermatomyositis` |

### Pathogenesis

The underlying mechanism is primarily a **humoral immune response** (antibody-mediated).

1.  Autoantibodies and complement (specifically the membrane attack complex or C5b-9) target the endothelium of `perimysial capillaries within the `skeletal muscle.
2.  This results in capillary destruction and `microvascular ischemia.
3.  The ischemic injury leads to characteristic atrophy of the muscle fibers predominantly at the periphery of the fascicles (perifascicular atrophy).

### Clinical Features

1.  **Muscle Weakness:** Symmetrical, **proximal** `muscle weakness (e.g., difficulty climbing stairs, rising from a chair, or combing hair).
2.  **Cutaneous Manifestations:**
    - **[[Dermatomyositis|Heliotrope rash]]:** A lilac or purple discoloration of the upper eyelids, often associated with periorbital edema.
    - **Gottron papules:** Erythematous, scaly plaques over the extensor surfaces of joints (especially knuckles, elbows, and knees).
3.  **Systemic Associations:** Dysphagia (due to oropharyngeal muscle involvement) and interstitial lung disease.
4.  **Paraneoplastic Risk:** In adults, `Dermatomyositis` has a strong association with underlying malignancies (e.g., visceral cancers like lung, gastric, or ovarian carcinoma) acting as a [[paraneoplastic syndrome]].

### Morphological Features (Muscle Biopsy)

A muscle biopsy is the gold standard for definitive diagnosis.

- **Inflammatory Infiltrates:** Predominantly composed of **B cells** and **CD4+ T cells**.
- **Location of Infiltrate:** Inflammation is primarily **perivascular** and in the `perimysium (the connective tissue surrounding muscle fascicles).
- **Muscle Fiber Changes:** The hallmark histologic finding is **`perifascicular atrophy`** (atrophic and degenerating muscle fibers located at the periphery of the muscle fascicle, while central fibers are relatively spared).

> [!warning] Diagram Alert
> cross-section of a skeletal muscle fascicle showing perifascicular atrophy and predominantly perivascular and perimysial inflammatory infiltrates

### Diagnosis

- **Serum Enzymes:** Elevated [[creatine kinase]] (CK) and `aldolase due to muscle breakdown.
- **Serology:** Positive `Antinuclear antibodies` and presence of `Anti-Jo-1`, `anti-SRP`, or `anti-Mi-2` antibodies.
- **Electromyography (EMG):** Shows myopathic changes.
- **Biopsy:** Demonstrates perimysial inflammation and `perifascicular atrophy`.

> **Mnemonic:** To easily remember the core features of Dermatomyositis, use the acronym **DERMA**:
>
> - **D** - `Dermatomyositis`
> - **E** - **E**rythema (`Heliotrope rash`)
> - **R** - **R**isk of malignancy (paraneoplastic association in adults)
> - **M** - **M**uscle weakness (proximal) / `anti-Mi-2` antibodies
> - **A** - `Anti-Jo-1` / **A**trophy (`perifascicular atrophy`)

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
