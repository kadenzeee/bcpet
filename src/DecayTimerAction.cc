#include "DecayTimerAction.hh"
#include "DecayTimeInfo.hh"

#include "G4Track.hh"
#include "G4Positron.hh"
#include "G4Event.hh"
#include "G4EventManager.hh"


DecayTimerAction::DecayTimerAction() = default;

G4ClassificationOfNewTrack DecayTimerAction::ClassifyNewTrack(const G4Track* track)
{
    if (track->GetDefinition() == G4Positron::Positron()) {

        const auto* event =
            G4EventManager::GetEventManager()->GetConstCurrentEvent();

        if (event) {
            auto* info = static_cast<DecayTimeInfo*>(
                const_cast<G4Event*>(event)->GetUserInformation()
            );

            if (info && !info->HasDecayTime()) {
                info->SetDecayTime(track->GetGlobalTime());
            }
        }
    }

    return fUrgent; // i had to spend so long figuring out what fUrgent was. i still don't know. but everything breaks if this is not here. so like. it stays i guess?
}

