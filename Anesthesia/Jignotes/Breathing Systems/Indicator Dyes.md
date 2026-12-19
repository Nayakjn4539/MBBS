---
status: pending
tags: []
subject: Anesthesia
topic: Breathing Systems
up: 70
---

# Indicator Dyes

# Breathing Systems: Indicator Dyes in Carbon Dioxide Absorbents

## Core Concept and Mechanism
Indicator dyes are essential safety components integrated into carbon dioxide (CO2) absorbents, such as soda lime, within the anesthesia breathing circuit. Their primary function is to provide a clear visual cue to the anesthesiologist that the chemical absorptive capacity of the granules has been exhausted.

*   *Mechanism of Action:* The dyes function as pH-sensitive chemical indicators. 
*   *Fresh Absorbent Phase:* When the absorbent is fresh, it is highly alkaline (pH > 10) due to the abundant presence of strong bases like sodium hydroxide, potassium hydroxide, or calcium hydroxide. This high alkalinity keeps the indicator dye in its baseline color state.
*   *Exhausted Absorbent Phase:* As the patient's exhaled CO2 passes through the canister, it reacts with water to form carbonic acid, which progressively neutralizes and depletes the alkaline hydroxides. When the absorptive capacity is finally overwhelmed, the accumulating carbonic acid drops the internal pH below 10, triggering a dramatic color shift in the dye.

## Types of Indicator Dyes and Color Changes
Ethyl violet is the most widely used indicator dye globally, but several other formulations exist depending on the manufacturer and the region of practice. 

| Indicator Dye | Color When Fresh | Color When Exhausted | Clinical Notes |
| :--- | :--- | :--- | :--- |
| **Ethyl Violet** | White | Purple | The most common indicator used worldwide. |
| **Phenolphthalein** | White | Pink / Purple | Another widely recognized alkaline indicator. |
| **Clayton Yellow** | Red | Yellow | Shifts from red to yellow as the alkalinity drops. |
| **Ethyl Orange** | Orange | Yellow | Shifts from orange to yellow upon exhaustion. |
| **Mimosa Z** | Red | White | Fades to white upon exhaustion. |
| **Durasorb** | Pink | White | Frequently used in India; loses its pink hue when depleted. |

*Funny & Easy to Remember Mnemonic for Ethyl Violet:*
*White is Right, Purple means Trouble!*
*   When the granules are *White*, the circuit is *Right* and ready to use. 
*   When they turn *Purple*, you are in *Trouble* (hypercapnia risk) and must change them immediately.

## The Danger of Color Reversion (Deceptive Recovery)
One of the most critical clinical phenomena to understand regarding indicator dyes is *Color Reversion*, which poses a significant safety hazard.

*   *What Happens:* If exhausted soda lime is left to "rest" without active gas flow (for example, over the weekend or between long surgical cases), the purple ethyl violet dye may slowly revert to its original white color.
*   *Why It Happens:* This deceptive color change occurs because of complex interactions involving residual strong base catalysts that superficially shift the pH back up in the resting granules. 
*   *The Danger:* An anesthesia provider might look at the rested, white canister during the pre-anesthesia machine check and falsely assume it is fresh and safe for use. However, there is absolutely no significant recovery of absorptive capacity. Once the machine is turned back on and connected to a patient, the dye will rapidly turn purple again, but the patient may have already been dangerously exposed to rebreathed CO2.
*   *The Solution:* Newer generation absorbents, such as *Amsorb Plus* and *Litholyme*, contain dyes that permanently change color. Once they turn purple, they do not revert to their original color, eliminating this deceptive risk.

## Clinical Guidelines for Absorbent Replacement
*   *Visual Replacement Threshold:* The absorbent canister must be replaced when **50% to 70%** of the granules have changed color. You should never wait for the entire canister to change color before replacing it.
*   *Beware of Channeling:* Gas takes the path of least resistance through loosely packed granules, a phenomenon known as *channeling*. Because of this, exhaustion typically begins where the exhaled gas enters the absorber and along the smooth inner walls of the canister. The outside of the canister might look fresh while the inner core is completely exhausted.
*   *The Ultimate Monitor:* While visual dye changes are helpful, they are not foolproof. The definitive and most reliable indicator of an exhausted CO2 absorbent is the presence of inspired CO2 on the capnograph. This manifests as an elevation of the baseline (Phase I) on the capnogram waveform, indicating that the patient is rebreathing carbon dioxide.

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
