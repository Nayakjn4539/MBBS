---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 433
---

# Chronic Or Healed Pericarditis

**[[Chronic pericarditis]]** represents the late, organizing, or healed stages of acute pericardial inflammation. It occurs when the `pericardial space undergoes organization, fibrosis, and scarring following an episode of acute inflammation (such as `fibrinous pericarditis, suppurative pericarditis, or `haemorrhagic pericarditis).

#### Classification of Chronic Pericarditis

The morphologic and clinical spectrum of healed or chronic pericardial disease is categorized into four major types:

| Type of Lesion                        | Primary Characteristic                         | Functional Impact                          |
| :------------------------------------ | :--------------------------------------------- | :----------------------------------------- |
| **Pericardial plaques**           | Focal fibrous thickenings                      | Insignificant                              |
| **Chronic adhesive pericarditis**     | Adhesions obliterating the `pericardial space` | Usually mild to moderate                   |
| **Adhesive mediastinopericarditis**   | Adhesions extending to the `mediastinum        | Severe (causes cardiac strain/hypertrophy) |
| **Chronic constrictive pericarditis** | Dense `fibrocalcific scar encasing the heart   | Severe (restricts diastolic filling)       |

---

#### 1. Chronic Adhesive Pericarditis

This condition is the direct result of the organization and healing of preceding acute pericarditis.

- **Pathogenesis:** The healing process begins with the formation of `granulation tissue and `neovascularisation.
- **Morphology:** Over time, `fibrous adhesions develop between the `parietal pericardium and the `visceral pericardium (epicardium).
- **Outcome:** These adhesions bridge and ultimately obliterate the normally fluid-filled `pericardial space`. It generally does not severely impair [[cardiac output]] unless it progresses to more restrictive forms.

> [!warning] Diagram Alert
> Cross-section of the heart demonstrating fibrous bands bridging the visceral and parietal layers, obliterating the pericardial space

#### 2. Adhesive Mediastinopericarditis

A more extensive and clinically significant form of adhesive disease.

- **Pathology:** `Fibrous adhesions` do not just obliterate the `pericardial sac; they extend outward to firmly attach the `parietal pericardium`to the surrounding`mediastinum` (such as the chest wall, pleura, and diaphragm).
- **Hemodynamic Effect:** During systole, the heart is forced to pull against the rigid surrounding structures. This massive mechanical workload leads to severe [[cardiac hypertrophy]] and dilation.

#### 3. Chronic Constrictive Pericarditis

This is a severe, late-stage complication characterized by the heart being encased in a rigid, unyielding shell.

- **Etiology:** It is most frequently the end-result of healing in tuberculous pericarditis or chronic `suppurative pericarditis`.
- **Morphology:** The heart is enclosed in a dense, rigid `fibrocalcific scar` that can be up to 1 cm thick.
- **Hemodynamic Effect:** The thick shell severely restricts diastolic expansion of the ventricles, dramatically limiting `cardiac output` and causing signs of right-sided [[heart failure]].
- _Note:_ Unlike adhesive mediastinopericarditis, the heart in true constrictive pericarditis cannot expand, so _cardiac hypertrophy is distinctly absent_ (the heart may even be atrophic).

> [!warning] Diagram Alert
> Gross appearance of the heart in chronic constrictive pericarditis, showing a thick, white, calcified shell encasing the myocardium

#### 4. Tuberculous Pericarditis

Though an active infection, its prolonged course and healing phase make it the classic precursor to constrictive pericardial disease.

- **Morphology:** The initial exudate is turbid, caseous, or blood-stained, and contains abundant fibrin.
- **Microscopy:** Typical tuberculous granulomas with central caseation necrosis are seen embedded within the pericardial wall. `Tubercles may be visible to the naked eye.
- **Sequelae:** These lesions rarely resolve completely; they almost always heal via dense [[fibrosis]] and `calcification, directly resulting in `chronic constrictive pericarditis`.

#### 5. Pericardial Plaques (Milk Spots / Soldier's Spots)

These are very common, benign, incidental findings at autopsy.

- **Morphology:** They appear as focal, pearly-white, opaque, smooth epicardial plaques.
- **Pathology:** They represent areas of localized, healed fibrosis from a prior, often asymptomatic, mild focal pericarditis. They are completely non-adherent and have no impact on cardiac function.

---

### Mnemonic to Remember the Types of Chronic Pericarditis

Remember the acronym **PACT**:

- **P** – **P**laques (`Pericardial plaques` / Milk spots)
- **A** – **A**dhesive (`Chronic adhesive pericarditis` & Mediastinopericarditis)
- **C** – **C**onstrictive (`Chronic constrictive pericarditis`)
- **T** – **T**uberculous (`Tuberculous pericarditis`)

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
