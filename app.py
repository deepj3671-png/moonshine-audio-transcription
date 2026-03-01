from moonshine_voice.transcriber import Transcriber

# તમારે અહીં તમારા મોડેલનો સાચો પાથ આપવો પડશે
# જો તમને પાથ ખબર ન હોય, તો મોટાભાગે તે યુઝર ફોલ્ડરમાં હોય છે.
model = Transcriber(model_path='path/to/your/downloaded/model') 

audio_file = 'sample.wav'
result = model.transcribe(audio_file)
print(result)