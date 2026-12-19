---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1510
---

# Stannius ligatures experiment

### Demonstration of Hierarchy of Pacemakers via Stannius Ligatures

The Stannius ligatures experiment is a classic physiological procedure performed on the amphibian heart (usually a frog) to demonstrate the hierarchy of pacemakers. It establishes that while different parts of the cardiac tissue possess innate automaticity, the region with the highest rate of impulse generation governs the overall heart rate.

> [!warning] Diagram Alert
> drawing of a frog heart indicating the exact anatomical placement of the first and second stannius ligatures along with their corresponding cardiogram tracings

#### 1. The Normal State (Pre-Ligature)
*   In the amphibian heart, the **sinus venosus** is the natural pacemaker.
*   When a normal cardiogram is recorded, the tracing reflects the normal sinus rhythm, which is the fastest inherent rhythm of the heart.
*   The electrical impulses generated here spread to the atria and then to the ventricles, coordinating a unified contraction.

#### 2. First Stannius Ligature
*   **Placement:** The first ligature is tied firmly at the sinoatrial junction, precisely on the **white crescentic line** (separating the sinus venosus from the atria).
*   **Physiological Effect:** The sinus venosus continues to beat at its normal, fast intrinsic rate because its pacemaker cells are unaffected. However, the impulses are blocked from reaching the rest of the heart.
*   **Resulting Rhythm:** After a brief period of cardiac arrest, the atria assume control and begin to generate their own impulses. The cardiogram now records an **atrial rhythm**.
*   **Observation:** The atrial rhythm is distinctly *slower* than the normal sinus rhythm, proving that the atrial pacemaker has a lower intrinsic rate of discharge.

#### 3. Second Stannius Ligature
*   **Placement:** A second ligature is placed exactly at the atrioventricular groove, completely separating the atria from the ventricles.
*   **Physiological Effect:** Impulses from the atria can no longer reach the ventricles.
*   **Resulting Rhythm:** The ventricles begin to beat at their own intrinsic rate, generating a **ventricular rhythm** (idioventricular rhythm).
*   **Observation:** The ventricular rhythm is *significantly slower* than both the atrial rhythm and the sinus rhythm.

#### Summary of Pacemaker Hierarchy in the Frog Heart

| Pacemaker Region | Relative Firing Rate | Cardiogram Result |
| :--- | :--- | :--- |
| **Sinus Venosus** | Fastest (Primary Pacemaker) | Normal Sinus Rhythm |
| **Atria** | Slower (Secondary Pacemaker) | Atrial Rhythm |
| **Ventricles** | Slowest (Tertiary Pacemaker) | Ventricular Rhythm |

*Mnemonic to remember the hierarchy of pacemakers in amphibians:* 
**S**inus **A**lways **V**ictorious!
(**S**inus venosus → **A**tria → **V**entricles)

#### Additional Experimental Applications
Placing Stannius ligatures is also used to intentionally induce a **quiescent heart** (a heart that has temporarily stopped beating due to the block). A quiescent heart preparation is essential in experimental cardiac physiology to study other fundamental properties of [[cardiac muscle]], such as:
*   **All-or-none law**
*   **[[Staircase phenomenon]]** (Treppe)
*   **Extrasystole** and **compensatory pause**
*   **Refractory period** of the myocardium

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
