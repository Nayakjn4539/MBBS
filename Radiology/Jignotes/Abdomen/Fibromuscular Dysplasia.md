---
status: pending
tags: []
subject: Radiology
topic: Abdomen
up: 115.1
Date: 2026-09-04
Time: 22:10
video link:
---
# Fibromuscular Dysplasia (FMD)

Fibromuscular dysplasia (also referred to historically as _fibromuscular hyperplasia_) is a **non-atherosclerotic, non-inflammatory vaso-occlusive disease** of unknown etiology. It primarily results in fibrous and muscular hyperplasia of the arterial wall (mural fibroplasia), leading to stenosis, aneurysm formation, and vascular fragility.

---

## Clinical Demographics & Key Arteriographic Distribution

FMD predominantly affects **young to middle-aged females**. If we represent the age of onset as variable \(A\), it typically presents at \(A < 50\) years.

The vascular abnormalities of FMD typically involve specific major arterial beds:

- **Renal Arteries (Most Common):** Involved in approximately 20% of all renal artery stenosis cases. It is **bilateral in 60%** of patients.
- **Carotid Arteries:** Commonly involves the **upper cervical segment** of the internal carotid artery. Unlike renal disease, carotid involvement is frequently asymptomatic, though it may coexist with renal artery FMD and systemic hypertension.
- **Atypical Sites:** Can also affect the vertebral, mesenteric, splanchnic, and coeliac arteries. UPPER-limb involvement (such as the brachial artery) is exceptionally rare but has been documented.


![Fimbromuscular Dysplasia CT Angio](https://learningradiology.com/caseofweek/caseoftheweekpix2/cow174arr.jpg)

---

## Radiological Hallmarks & Angiographic Signs

Angiography is the gold standard for diagnosing FMD, revealing classic vascular wall remodeling:

### 1. The "String of Beads" Sign
The characteristic angiographic hallmark is the **"string of beads"** appearance. This pattern is caused by **alternating zones of smooth stenosis and saccular dilatation/aneurysm**. These dilatations represent areas where the arterial media is severely thinned and weakened, leading to focal ectasia.

### 2. Sparing of the Ostium

Unlike atherosclerotic disease, FMD typically affects the **mid-to-distal segments** of the main renal artery and can extend into the hilar branches. The proximal 2 cm of the renal artery and the ostium are characteristically spared.

### 3. Post-Stenotic Aneurysms

Turbulent, high-velocity eddy flows distal to a narrowed segment in FMD can wear down the vascular wall, producing highly visible **post-stenotic aneurysms**.

---

## Differential Diagnosis of Beaded Arteries

It is vital for students to distinguish true FMD from its key radiological mimics:

|Feature|Fibromuscular Dysplasia (FMD)|Atherosclerotic Stenosis|Segmental Arterial Mediolysis (SAM)|Beaded Spasm (Stationary Waves)|
|:--|:--|:--|:--|:--|
|**Primary Demographics**|Younger females• Age \(A < 50\) years|Older males predominantly• Age over 50 years|Older adults predominantly• Age over 50 years|Variable patients• Often associated with Buerger's disease|
|**Typical Location**|Mid-to-distal renal• Upper cervical internal carotid|Proximal 2 cm of the renal artery• Aortic ostium|Mesenteric arteries• Coeliac axis and branches|Femoral and popliteal arteries predominantly|
|**Bilateral Rate**|High• Bilateral in 60% of renal cases|Moderate• Bilateral in 30% of renal cases|Variable|Can be bilateral, but never truly symmetrical|
|**Angiographic Pattern**|**Asymmetrical and less regular** "string of beads"|Concentric or eccentric plaque narrowing ± calcification|Alternating stenoses and dilatations|**Highly regular and perfectly symmetrical** "chain of pearls"|
|**Pathophysiology**|Non-inflammatory, non-atherosclerotic mural fibroplasia|Intimal lipid plaques with fibrous caps ± calcification|Non-inflammatory, non-atherosclerotic mediolysis|Physical phenomenon due to transient arterial pressure waves|
|**Clinical Context**|Renovascular hypertension and vascular dissections|Cardiovascular disease, smoking, diabetes, renal failure|High risk of acute vascular dissection and severe hemorrhage|Disappears upon withdrawing or repositioning the catheter tip|

---

## High-Yield Treatment & Interventional Radiologist's Perspective

FMD represents a **radiological success story** for catheter-based intervention:

- **PTA Efficacy:** Stenoses caused by FMD **respond exceptionally well to Percutaneous Transluminal Angioplasty (PTA) alone**. Standard balloon dilation disrupts the hyperplastic fibrous rings without the need for routine stenting.
- **Contrast with Atherosclerosis:** Atherosclerotic lesions located at the ostium are caused by calcified plaque extending from the aortic wall. These are prone to elastic recoil and demonstrate poor results with angioplasty alone, almost always requiring **primary stenting**. FMD, being distal and non-calcified, avoids this limitation.
- **Clinical Goal:** Successful renal PTA in FMD patients directly treats the underlying hyperreninemic state, offering a highly effective cure or marked improvement for **renovascular hypertension**.

---

## Important Complications

Students must remain vigilant for secondary FMD complications:

1. **Spontaneous Renal & Carotid Dissection:** The architectural weakness of the thinned arterial media pre-disposes FMD patients to spontaneous dissection and occlusion.
2. **Ischemic Manifestations:** Depending on the bed affected, FMD can lead to mesenteric ischemia (abdominal angina) or upper limb digital ischemia.

---

## Mnemonic

To easily recall FMD's core characteristics on your exams, remember the **B-E-A-D-S** mnemonic:

- **B** – **Bilateral** in the majority of renal cases (60% bilateral renal artery involvement).
- **E** – **Early onset** (predominantly young females, \(A < 50\) years of age).
- **A** – **Angioplasty (PTA)** works wonderfully _alone_ (unlike ostial atherosclerotic lesions).
- **D** – **Distal and mid-arterial** segments are affected (sparing the proximal ostium).
- **S** – **"String of beads"** asymmetric pattern on angiography.

💡 _Clinical Pearl: If you see a beautifully beaded artery in a young female with secondary hypertension, think FMD first! If you see perfectly symmetrical beading in the lower limb that resolves when the wire is pulled, it is simply a beaded spasm!_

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
